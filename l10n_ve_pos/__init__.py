from . import models
from . import report
from . import controllers
from . import wizard

import logging
_logger = logging.getLogger(__name__)

old_module = "serviplus_pos"
new_module = "l10n_ve_pos"

def pre_init_hook(env):
    reassign_xml_groups_ids(env.cr)

def reassign_xml_groups_ids(env):
    execute_script_sql(env, "group_")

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
    pos_config_ref = env.ref("point_of_sale.pos_config_main", raise_if_not_found=False)
    if not pos_config_ref and "pos.config" in env:
        config = env["pos.config"].search([], limit=1)
        if not config:
            config = env["pos.config"].create({"name": "Shop"})
        imd = env["ir.model.data"].sudo().search([
            ("module", "=", "point_of_sale"),
            ("name", "=", "pos_config_main"),
        ], limit=1)
        if not imd:
            env["ir.model.data"].sudo().create({
                "name": "pos_config_main",
                "module": "point_of_sale",
                "model": "pos.config",
                "res_id": config.id,
                "noupdate": True,
            })

