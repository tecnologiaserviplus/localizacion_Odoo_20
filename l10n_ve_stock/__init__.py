from . import models
from . import wizard

old_module = "serviplus_stock"
new_module = "l10n_ve_stock"

def pre_init_hook(env):
    reassign_xml_groups_ids(env.cr)
    reassign_xml_product_category_ids(env.cr)

def reassign_xml_groups_ids(env):
    execute_script_sql(env, "group_")

def reassign_xml_product_category_ids(env):
    execute_script_sql(env, "product_category_multi_company_rule")

def execute_script_sql(env, xml_id_prefix):    
    env.execute(
        """
        UPDATE ir_model_data
        SET module=%s
        WHERE module=%s AND name LIKE %s
        """,
        (new_module, old_module, f"{xml_id_prefix}%"),
    )

def post_init_hook(env):
    cr = env.cr
    cr.execute(
        """
        SELECT EXISTS (
            SELECT FROM information_schema.tables 
            WHERE table_schema = 'public' AND table_name = 'delivery_carrier'
        )
        """
    )
    if cr.fetchone()[0]:
        cr.execute("SELECT count(*) FROM delivery_carrier WHERE id = 2")
        if cr.fetchone()[0] == 0:
            cr.execute("SELECT id FROM product_product LIMIT 1")
            prod = cr.fetchone()
            prod_id = prod[0] if prod else None
            if prod_id:
                cr.execute("SELECT count(*) FROM delivery_carrier WHERE id = 1")
                if cr.fetchone()[0] == 0:
                    cr.execute(
                        "INSERT INTO delivery_carrier (id, name, product_id, active) VALUES (1, 'Delivery Standard', %s, true) ON CONFLICT DO NOTHING",
                        (prod_id,),
                    )
                cr.execute(
                    "INSERT INTO delivery_carrier (id, name, product_id, active) VALUES (2, 'Free Delivery', %s, true) ON CONFLICT DO NOTHING",
                    (prod_id,),
                )
                cr.execute("SELECT pg_get_serial_sequence('delivery_carrier', 'id')")
                seq = cr.fetchone()
                if seq and seq[0]:
                    cr.execute(f"SELECT setval('{seq[0]}', (SELECT max(id) FROM delivery_carrier))")

