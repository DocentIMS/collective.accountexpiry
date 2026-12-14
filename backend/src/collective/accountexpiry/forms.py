"""Classic UI: keep the expiry date off people's own personal information form.

The field is in the profile schema so that Site Administrators get it when
they edit someone. Without this, people would also get it, editable, on their
own form, and an error on saving a change to it. (@userschema does the same
for Volto: see services.py.)
"""

from collective.accountexpiry.expiry import FIELD
from collective.accountexpiry.plugin import MANAGE_USERS
from plone import api
from plone.app.users.schema import IUserDataSchema
from plone.z3cform.fieldsets.extensible import FormExtender
from zope.interface.interfaces import IInterface

import contextlib


class HideExpiryDate(FormExtender):
    """Takes the field out of the user data forms for people who can't set it."""

    def update(self):
        schema = getattr(self.form, "schema", None)
        if not IInterface.providedBy(schema):
            return
        if not schema.isOrExtends(IUserDataSchema):
            return
        if api.user.has_permission(MANAGE_USERS, obj=api.portal.get()):
            return
        with contextlib.suppress(KeyError):
            self.remove(FIELD)
