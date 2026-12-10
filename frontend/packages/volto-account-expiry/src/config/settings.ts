import type { ConfigType } from '@plone/registry';
import ExpiryBanner from '../components/ExpiryBanner';
import { myExpiry } from '../components/myExpiry';
import '../theme/account-expiry.css';

declare module '@plone/types' {
  export interface SettingsConfig {
    accountExpiry?: {
      /**
       * The site's time zone, such as 'America/Chicago', so the banner and
       * the Users control panel count days as the backend does. Leave it
       * unset to use each visitor's own time zone.
       */
      timeZone?: string;
    };
  }
}

export default function install(config: ConfigType) {
  config.settings.accountExpiry = {
    timeZone: undefined,
    ...config.settings.accountExpiry,
  };

  // The logged-in user's own expiry date, for the banner.
  config.addonReducers = { ...config.addonReducers, myExpiry };

  // The warning banner for a logged-in user whose account expires soon,
  // above the content of every page. aboveContent is in every Volto site;
  // see the README to move it, for example to Volto Light Theme's
  // aboveHeader slot.
  config.registerSlotComponent({
    slot: 'aboveContent',
    name: 'AccountExpiryBanner',
    component: ExpiryBanner,
  });

  return config;
}
