# Account Expiry (@plone-collective/volto-account-expiry)

[![npm](https://img.shields.io/npm/v/@plone-collective/volto-account-expiry)](https://www.npmjs.com/package/@plone-collective/volto-account-expiry)
[![CI](https://github.com/collective/collective.accountexpiry/actions/workflows/main.yml/badge.svg)](https://github.com/collective/collective.accountexpiry/actions/workflows/main.yml)

Give a Plone user account an expiry date.
This is the Volto 18 frontend of [`collective.accountexpiry`](https://pypi.org/project/collective.accountexpiry/), which you need on the backend.

- **A banner reminds people.** Whenever someone is logged in during the last 14 days of their account, a banner on every page says when it expires. They can close it, and it comes back once on the day before.
- **You see every date.** The Users control panel shows each account's expiry date under the user's name, and "Expired" in red once it has passed.
- **It fits your site.** Choose the time zone, where the banner goes, and its colours.

## Install

1.  Add `@plone-collective/volto-account-expiry` to your frontend's `package.json`.

    ```json
    "dependencies": {
        "@plone-collective/volto-account-expiry": "*"
    }
    ```

2.  Add it to the add-ons in your `volto.config.js`.

    ```javascript
    const addons = ['@plone-collective/volto-account-expiry'];
    ```

## Settings

To count days in the site's time zone, as the backend does, instead of each visitor's:

```javascript
config.settings.accountExpiry = {
  timeZone: 'America/Chicago',
};
```

The banner is in Volto's `aboveContent` slot.
To move it, for example to Volto Light Theme's `aboveHeader` slot:

```javascript
import ExpiryBanner from '@plone-collective/volto-account-expiry/components/ExpiryBanner';

config.unRegisterSlotComponent('aboveContent', 'AccountExpiryBanner', 0);
config.registerSlotComponent({
  slot: 'aboveHeader',
  name: 'AccountExpiryBanner',
  component: ExpiryBanner,
});
```

Its colours are CSS custom properties, such as `--account-expiry-background`; the [full documentation](https://github.com/collective/collective.accountexpiry#colours) lists them all.

## Develop

This add-on is developed with pnpm workspaces and Volto 18; you need Node.js 22, pnpm and Make.

```shell
git clone https://github.com/collective/collective.accountexpiry.git
cd collective.accountexpiry
make install
make backend-create-site
make backend-start          # http://localhost:8080/
cd frontend && make start   # in another shell: http://localhost:3000/
```

In `frontend/`:

| Command | What it does |
| --- | --- |
| `make lint` | Runs ESLint, Prettier and Stylelint |
| `make format` | Fixes what they can |
| `make test` | Runs the unit tests |
| `make i18n` | Updates the translation files |

## License

The project is licensed under the MIT license.
