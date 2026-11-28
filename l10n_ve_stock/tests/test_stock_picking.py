from odoo.tests import TransactionCase, tagged
from odoo.exceptions import UserError


@tagged("post_install", "-at_install", "l10n_ve_stock")
class TestStockPickingActionPickingDeliveryType(TransactionCase):

    def setUp(self):
        super().setUp()
        self.assertIn("stock.reference", self.env)
        self.partner = self.env["res.partner"].create({"name": "Cliente Test"})
        self.picking_type = self.env.ref("stock.picking_type_out")
        self.reference = self.env["stock.reference"].create({"name": "Ref Test"})
        self.location_stock = self.env.ref("stock.stock_location_stock")
        self.location_customer = self.env.ref("stock.stock_location_customers")
        self.product = self.env["product.product"].create({
            "name": "Producto Ref Test",
            "type": "consu",
            "is_storable": True,
        })
        uom_unit = self.env.ref("uom.product_uom_unit")
        self.picking1 = self.env["stock.picking"].create({
            "partner_id": self.partner.id,
            "picking_type_id": self.picking_type.id,
            "location_id": self.location_stock.id,
            "location_dest_id": self.location_customer.id,
            "type_delivery_step": "out",
            "name": "Picking 1",
            "move_ids": [(0, 0, {
                "product_id": self.product.id,
                "product_uom_qty": 1.0,
                "uom_id": uom_unit.id,
                "location_id": self.location_stock.id,
                "location_dest_id": self.location_customer.id,
                "reference_ids": [(6, 0, [self.reference.id])],
            })],
        })
        self.picking2 = self.env["stock.picking"].create({
            "partner_id": self.partner.id,
            "picking_type_id": self.picking_type.id,
            "location_id": self.location_stock.id,
            "location_dest_id": self.location_customer.id,
            "type_delivery_step": "out",
            "name": "Picking 2",
            "move_ids": [(0, 0, {
                "product_id": self.product.id,
                "product_uom_qty": 1.0,
                "uom_id": uom_unit.id,
                "location_id": self.location_stock.id,
                "location_dest_id": self.location_customer.id,
                "reference_ids": [(6, 0, [self.reference.id])],
            })],
        })
        self.picking3 = self.env["stock.picking"].create({
            "partner_id": self.partner.id,
            "picking_type_id": self.picking_type.id,
            "location_id": self.location_stock.id,
            "location_dest_id": self.location_customer.id,
            "type_delivery_step": "out",
            "name": "Picking 3",
            "move_ids": [(0, 0, {
                "product_id": self.product.id,
                "product_uom_qty": 1.0,
                "uom_id": uom_unit.id,
                "location_id": self.location_stock.id,
                "location_dest_id": self.location_customer.id,
                "reference_ids": [(6, 0, [self.reference.id])],
            })],
        })

    def test_action_with_multiple_pickings(self):
        action = self.picking1._get_action_picking_delivery_type("out")
        self.assertIn("domain", action)
        self.assertIn(self.picking2.id, action["domain"][0][2])
        self.assertIn(self.picking3.id, action["domain"][0][2])
        self.assertNotIn(self.picking1.id, action["domain"][0][2])

    def test_action_with_single_picking(self):
        self.picking2.unlink()
        self.picking3.unlink()
        with self.assertRaises(UserError):
            self.picking1._get_action_picking_delivery_type("out")

    def test_action_no_pickings_raises(self):
        self.picking1.move_ids.reference_ids = False
        with self.assertRaises(UserError):
            self.picking1._get_action_picking_delivery_type("out")