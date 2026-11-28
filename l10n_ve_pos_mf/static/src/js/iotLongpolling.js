/** @odoo-module */
/* global posmodel */

import { _t } from "@web/core/l10n/translation";
import { IoTLongpolling } from "@iot/network_utils/iot_longpolling";
import { patch } from "@web/core/utils/patch";

patch(IoTLongpolling.prototype, {
    setup(deps) {
        super.setup(...arguments);
        this.hardwareProxy = deps?.hardware_proxy;
        this.POLL_TIMEOUT = 100000;
        this.ACTION_TIMEOUT = 100000;
    },
});
