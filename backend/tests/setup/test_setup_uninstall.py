from collective.accountexpiry import PACKAGE_NAME

import pytest


class TestSetupUninstall:
    @pytest.fixture(autouse=True)
    def uninstalled(self, installer):
        installer.uninstall_product(PACKAGE_NAME)

    def test_addon_uninstalled(self, installer):
        """Test if collective.accountexpiry is uninstalled."""
        assert installer.is_product_installed(PACKAGE_NAME) is False

    def test_browserlayer_not_registered(self, browser_layers):
        """Test that IBrowserLayer is not registered."""
        from collective.accountexpiry.interfaces import IBrowserLayer

        assert IBrowserLayer not in browser_layers

    def test_plugin_removed(self, portal):
        """The expiry plugin, and the dates it kept, are gone."""
        from collective.accountexpiry.expiry import PLUGIN_ID

        assert PLUGIN_ID not in portal.acl_users.objectIds()

    def test_field_removed(self):
        """The Expiry date field is no longer in the user schema."""
        from collective.accountexpiry.expiry import FIELD
        from plone.app.users.browser.schemaeditor import serialize_ttw_schema

        assert f'name="{FIELD}"' not in serialize_ttw_schema()
