"""Images of the skin layers (skins/*_images)."""

from plone import api
from plone.formwidget.namedfile.converter import b64encode_file
from plonetheme.imioapps.testing import DMS_INTEGRATION
from Products.CMFPlone.browser.favicon import SiteFavicon

import os
import unittest


PACKAGE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def package_file(path):
    with open(os.path.join(PACKAGE_DIR, path), "rb") as f:
        return f.read()


class TestImages(unittest.TestCase):

    layer = DMS_INTEGRATION

    def test_images(self):
        portal = self.layer["portal"]
        # used through portal_url/<name> by imio.esign, collective.contact.plonegroup, Products.PloneMeeting
        for name in ("spinner_small.gif", "spinner.gif"):
            self.assertEqual(
                portal.restrictedTraverse(name)._readFile(0),
                package_file("skins/imioapps_images/" + name),
                name,
            )
        # dmsmailskin's logo and favicon are the site logo and favicon (Plone 6: registry, not skin layers)
        logo = portal.restrictedTraverse("@@site-logo")._getFile()
        self.assertEqual(logo.data, package_file("profiles/dmsmailskin/logo.png"))
        self.assertEqual(logo.getImageSize(), (42, 32))
        favicon = portal.restrictedTraverse("@@favicon.ico")
        self.assertEqual(
            favicon._getFile().data, package_file("profiles/dmsmailskin/favicon.ico")
        )
        self.assertEqual(favicon._getFile().contentType, "image/vnd.microsoft.icon")
        # no skin image shadows Plone's favicon.ico view (Plone 4: skin layer copies of logo.png and favicon.ico):
        # the favicon changed in the Site control panel is served
        api.portal.set_registry_record(
            "plone.site_favicon", b64encode_file("site.ico", b"site favicon")
        )
        favicon = portal.restrictedTraverse("favicon.ico")
        self.assertIsInstance(favicon, SiteFavicon)
        self.assertEqual(favicon._getFile().data, b"site favicon")
