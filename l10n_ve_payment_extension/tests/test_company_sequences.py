from odoo.tests import TransactionCase, tagged


RETENTION_CODES = {
    "retention.iva.control.number": 8,
    "retention.islr.control.number": 5,
    "retention.municipal.control.number": 5,
}


@tagged("post_install", "-at_install", "l10n_ve_payment_extension")
class TestCompanyRetentionSequences(TransactionCase):
    """Tests automatic creation of retention control sequences per company."""

    def _get_company_sequences(self, company):
        return self.env["ir.sequence"].search(
            [
                ("company_id", "=", company.id),
                ("code", "in", list(RETENTION_CODES.keys())),
            ]
        )

    def test_01_new_company_creates_retention_control_sequences(self):
        company = self.env["res.company"].create({"name": "Galpego Retention Test"})
        sequences = self._get_company_sequences(company)
        by_code = {seq.code: seq for seq in sequences}

        self.assertEqual(set(by_code.keys()), set(RETENTION_CODES.keys()))
        for code, expected_padding in RETENTION_CODES.items():
            self.assertTrue(by_code[code].active)
            self.assertEqual(by_code[code].padding, expected_padding)

        self.env["res.company"].create_missing_retention_control_sequences()
        self.assertEqual(len(self._get_company_sequences(company)), 3)

    def test_02_create_missing_retention_control_sequences_backfills_only_missing(self):
        company = self.env["res.company"].create({"name": "Inversiones Retention Test"})
        sequences = self._get_company_sequences(company)
        iva_seq = sequences.filtered(lambda s: s.code == "retention.iva.control.number")
        (sequences - iva_seq).unlink()

        self.env["res.company"].create_missing_retention_control_sequences()
        restored = self._get_company_sequences(company)
        self.assertEqual(set(restored.mapped("code")), set(RETENTION_CODES.keys()))
        self.assertIn(iva_seq, restored)
        self.assertEqual(len(restored), 3)
