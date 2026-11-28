/** @odoo-module **/

import { registry } from '@web/core/registry';
import { IoTLongpolling } from '@iot/network_utils/iot_longpolling';

export class ServiplusIoTLongpolling extends IoTLongpolling {
  static serviceDependencies = ['notification'];

  setup(deps) {
    super.setup(deps);
    this.POLL_TIMEOUT = 6000000;
    this.ACTION_TIMEOUT = 1600000;
  }
}

export const iotLongpollingService = {
  dependencies: ['notification'],
  start(_, deps) {
    return new ServiplusIoTLongpolling(deps);
  }
};

registry.category('services').add('iot_longpolling', iotLongpollingService, { force: true });
