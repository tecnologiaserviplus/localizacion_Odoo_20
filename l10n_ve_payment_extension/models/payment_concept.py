import csv
import os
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
        file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'decreto_1818.csv')
        if not os.path.exists(file_path):
            _logger.warning("No se encontró el archivo decreto_1818.csv para cargar conceptos ISLR.")
            return

        type_person_map = {
            ('natural', 'True'): self.env.ref('l10n_ve_payment_extension.type_person_l10n_ve_payment_extension').id,
            ('natural', 'False'): self.env.ref('l10n_ve_payment_extension.type_person_two_l10n_ve_payment_extension').id,
            ('juridica', 'True'): self.env.ref('l10n_ve_payment_extension.type_person_three_l10n_ve_payment_extension').id,
            ('juridica', 'False'): self.env.ref('l10n_ve_payment_extension.type_person_four_l10n_ve_payment_extension').id,
            ('financiera', 'False'): self.env.ref('l10n_ve_payment_extension.type_person_five_l10n_ve_payment_extension').id,
            ('otra_pj', 'False'): self.env.ref('l10n_ve_payment_extension.type_person_six_l10n_ve_payment_extension').id,
            ('radio', 'True'): self.env.ref('l10n_ve_payment_extension.type_person_seven_l10n_ve_payment_extension').id,
        }

        tax_unit = self.env['tax.unit'].search([('status', '=', True)], limit=1)
        if not tax_unit:
            _logger.warning("No hay Unidades Tributarias activas. Creando una por defecto para poder crear tarifas.")
            tax_unit = self.env['tax.unit'].create({
                'name': '0,43 (Auto-Generada)',
                'value': 0.43,
                'status': True
            })

        concepts_dict = {}
        
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Limpiar el nombre del concepto (quitar (PNR), (PJD), etc.)
                clean_name = row['concepto'].replace(' (PNR)', '').replace(' (PNNR)', '').replace(' (PJD)', '').replace(' (PJND)', '').strip()
                
                if clean_name not in concepts_dict:
                    concepts_dict[clean_name] = []
                
                percentage = float(row['porcentaje'])
                aplica_sustraendo = str(row.get('aplica_sustraendo', 'False')).lower().strip() == 'true'
                usa_tarifa_2 = str(row.get('usa_tarifa_2', 'False')).lower().strip() == 'true'
                
                if usa_tarifa_2:
                    tariff = self.env.ref('l10n_ve_payment_extension.fees_retention_data_percentage_five_l10n_ve_payment_extension', raise_if_not_found=False)
                    if not tariff:
                        _logger.error("No se encontró la Tarifa N° 2 (Acumulativa) en el sistema.")
                        continue
                else:
                    # Buscar o crear la tarifa regular (fees.retention)
                    tariff = self.env['fees.retention'].search([
                        ('percentage', '=', percentage),
                        ('apply_subtracting', '=', aplica_sustraendo),
                        ('status', '=', True)
                    ], limit=1)
                    
                    if not tariff:
                        tariff_name = f"{percentage}%"
                        if aplica_sustraendo:
                            tariff_name += " (Aplica Sustraendo)"
                        
                        tariff = self.env['fees.retention'].create({
                            'name': tariff_name,
                            'percentage': percentage,
                            'apply_subtracting': aplica_sustraendo,
                            'tax_unit_ids': tax_unit.id,
                            'status': True,
                            'accumulated_rate': False
                        })
                
                tipo_persona_val = row['tipo_persona'].lower().strip()
                residente_val = row['residente'].strip()
                type_person_id = type_person_map.get((tipo_persona_val, residente_val))
                
                if not type_person_id:
                    _logger.error("Tipo de persona no mapeado o no encontrado: %s, %s para el concepto %s", tipo_persona_val, residente_val, clean_name)
                    continue
                
                # Para evitar duplicados de código
                code_val = row['codigo']
                if code_val.startswith('0'):
                    # Serviplus usa códigos numéricos como enteros (ej: 2 en vez de 002)
                    code_val = str(int(code_val))

                concepts_dict[clean_name].append({
                    'code': code_val,
                    'pay_from': 0.13 if aplica_sustraendo else 0.00,
                    'percentage_tax_base': float(row['base_imponible']),
                    'tariff_id': tariff.id,
                    'type_person_id': type_person_id
                })

        for concept_name, lines in concepts_dict.items():
            concept = self.env['payment.concept'].search([('name', '=', concept_name)], limit=1)
            if not concept:
                self.env['payment.concept'].create({
                    'name': concept_name,
                    'status': True,
                    'line_payment_concept_ids': [(0, 0, line) for line in lines]
                })
            else:
                # El comando (5, 0, 0) elimina las líneas existentes para recrearlas con la versión limpia del CSV
                concept.write({
                    'line_payment_concept_ids': [(5, 0, 0)] + [(0, 0, line) for line in lines]
                })