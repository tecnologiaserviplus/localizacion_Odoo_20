import csv
from odoo.modules import get_module_resource
from odoo import api, models, fields, _
from odoo.exceptions import UserError, ValidationError

import logging
_logger = logging.getLogger(__name__)

class PaymentConcept(models.Model):
    _name = "payment.concept"
    _description = "Payment Concept"

    name = fields.Char(string="Description", required=True, store=True)
    line_payment_concept_ids = fields.One2many(
        "payment.concept.line", "payment_concept_id", "Payment Concept Line", 
        store=True
    )
    status = fields.Boolean(default=True, string="Active?", store=True)

    @api.constrains("line_payment_concept_ids")
    def _constraint_line_payment_concept_ids(self):
        for record in self:
            type_person_ids = []
            for line in record.line_payment_concept_ids:
                if line.type_person_id.id in type_person_ids:
                    continue
                else:
                    type_person_ids.append(line.type_person_id.id)

    @api.model
    def _load_islr_concepts_from_csv(self):
        file_path = get_module_resource('l10n_ve_payment_extension', 'data', 'decreto_1818.csv')
        if not file_path:
            _logger.warning("No se encontró el archivo decreto_1818.csv para cargar conceptos ISLR.")
            return

        type_person_map = {
            ('natural', 'True'): self.env.ref('l10n_ve_payment_extension.type_person_l10n_ve_payment_extension').id,
            ('natural', 'False'): self.env.ref('l10n_ve_payment_extension.type_person_two_l10n_ve_payment_extension').id,
            ('juridica', 'True'): self.env.ref('l10n_ve_payment_extension.type_person_three_l10n_ve_payment_extension').id,
            ('juridica', 'False'): self.env.ref('l10n_ve_payment_extension.type_person_four_l10n_ve_payment_extension').id,
        }

        tax_unit = self.env['tax.unit'].search([('status', '=', True)], limit=1)
        if not tax_unit:
            _logger.error("No hay Unidades Tributarias activas, no se pueden crear tarifas de ISLR.")
            return

        concepts_dict = {}
        
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Limpiar el nombre del concepto (quitar (PNR), (PJD), etc.)
                clean_name = row['concepto'].replace(' (PNR)', '').replace(' (PNNR)', '').replace(' (PJD)', '').replace(' (PJND)', '').strip()
                
                if clean_name not in concepts_dict:
                    concepts_dict[clean_name] = []
                
                percentage = float(row['porcentaje'])
                sustraendo = float(row['sustraendo_bs'])
                usa_tarifa_2 = row.get('usa_tarifa_2', 'False').lower() == 'true'
                apply_subtracting = sustraendo > 0
                
                if usa_tarifa_2:
                    tariff = self.env.ref('l10n_ve_payment_extension.fees_retention_data_percentage_five_l10n_ve_payment_extension', raise_if_not_found=False)
                    if not tariff:
                        _logger.error("No se encontró la Tarifa N° 2 (Acumulativa) en el sistema.")
                        continue
                else:
                    # Buscar o crear la tarifa regular (fees.retention)
                    tariff = self.env['fees.retention'].search([
                        ('percentage', '=', percentage),
                        ('apply_subtracting', '=', apply_subtracting),
                        ('status', '=', True)
                    ], limit=1)
                    
                    if not tariff:
                        tariff_name = f"{percentage}%"
                        if apply_subtracting:
                            tariff_name += " (Aplica Sustraendo)"
                        
                        tariff = self.env['fees.retention'].create({
                            'name': tariff_name,
                            'percentage': percentage,
                            'apply_subtracting': apply_subtracting,
                            'tax_unit_ids': tax_unit.id,
                            'status': True,
                            'accumulated_rate': False
                        })
                
                type_person_id = type_person_map.get((row['tipo_persona'].lower(), row['residente']))
                
                # Para evitar duplicados de código
                code_val = row['codigo']
                if code_val.startswith('0'):
                    # Binaural usa códigos numéricos como enteros (ej: 2 en vez de 002)
                    code_val = str(int(code_val))

                concepts_dict[clean_name].append({
                    'code': code_val,
                    'pay_from': 0.13 if apply_subtracting else 0.00,
                    'percentage_tax_base': float(row['base_imponible']),
                    'tariff_id': tariff.id,
                    'type_person_id': type_person_id
                })

        for concept_name, lines in concepts_dict.items():
            # Validación de líneas existentes
            new_lines = self.validate_concept_lines(lines)
            if not new_lines:
                continue
                
            concept = self.env['payment.concept'].search([('name', '=', concept_name)], limit=1)
            if not concept:
                self.env['payment.concept'].create({
                    'name': concept_name,
                    'status': True,
                    'line_payment_concept_ids': [(0, 0, line) for line in new_lines]
                })
            else:
                concept.write({
                    'line_payment_concept_ids': [(0, 0, line) for line in new_lines]
                })

    def validate_concept_lines(self, concept_lines):
        existing_codes = self.env['payment.concept.line'].search([]).mapped('code')
        # Filtramos por código
        valid_lines = []
        for line in concept_lines:
            if str(line['code']) not in existing_codes:
                valid_lines.append(line)
        return valid_lines