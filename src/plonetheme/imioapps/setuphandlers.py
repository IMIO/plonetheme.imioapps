from plone import api
from plone.base.interfaces import INonInstallable
from plone.formwidget.namedfile.converter import b64encode_file
from plone.registry.interfaces import IRegistry
from zope.component import getUtility
from zope.interface import implementer

import os


PROFILES = os.path.join(os.path.dirname(__file__), "profiles")
SKINS = ("dmsmailskin", "plonemeetingskin", "pstskin", "urbanskin")


@implementer(INonInstallable)
class HiddenProfiles:
    def getNonInstallableProfiles(self):
        return ["plonetheme.imioapps:uninstall", "plonetheme.imioapps:testing"]


def _image(skin, filename):
    """profiles/<skin>/<filename> as a site logo/favicon record value, None if the skin has none."""
    path = os.path.join(PROFILES, skin, filename)
    if os.path.exists(path):
        with open(path, "rb") as f:
            return b64encode_file(filename, f.read())


def _set_image(record, skin, filename):
    """Store profiles/<skin>/<filename> in the empty site logo/favicon record."""
    value = _image(skin, filename)
    if api.portal.get_registry_record(record) or value is None:
        return False
    api.portal.set_registry_record(record, value)
    return True


def set_logo_and_favicon(skin):
    """Plone 6 takes the logo and favicon from the registry: a skin layer copy would shadow them."""
    _set_image("plone.site_logo", skin, "logo.png")
    if _set_image("plone.site_favicon", skin, "favicon.ico"):
        api.portal.set_registry_record(
            "plone.site_favicon_mimetype", "image/vnd.microsoft.icon"
        )


def post_install_dmsmailskin(context):
    set_logo_and_favicon("dmsmailskin")


def post_install_plonemeetingskin(context):
    set_logo_and_favicon("plonemeetingskin")


def post_install_pstskin(context):
    set_logo_and_favicon("pstskin")


def post_install_urbanskin(context):
    set_logo_and_favicon("urbanskin")


def uninstall(context):
    """Empty the site logo and favicon records still holding the image of a skin profile."""
    registry = getUtility(IRegistry)
    for record, filename in (
        ("plone.site_logo", "logo.png"),
        ("plone.site_favicon", "favicon.ico"),
    ):
        if registry[record] in [_image(skin, filename) for skin in SKINS]:
            registry[record] = None
