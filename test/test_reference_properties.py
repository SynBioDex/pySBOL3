"""Round-trip regressions for URI-valued properties."""

import unittest

import sbol3


class TestReferenceProperties(unittest.TestCase):
    def test_activity_keeps_an_external_informed_by_reference(self):
        prior = "https://example.org/prior"
        activity = sbol3.Activity("https://example.org/activity", informed_by=[prior])
        document = sbol3.Document()
        document.add(activity)
        restored = sbol3.Document()
        restored.read_string(document.write_string(sbol3.TURTLE), sbol3.TURTLE)
        loaded = restored.find(activity.identity)
        self.assertIsInstance(loaded, sbol3.Activity)
        self.assertEqual(list(loaded.informed_by), [prior])

    def test_role_integration_is_distinct_from_feature_roles(self):
        role = "https://identifiers.org/SO:0000110"
        integration = sbol3.SBOL3_NS + "mergeRoles"
        carrier = sbol3.Component("https://example.org/carrier", sbol3.SBO_DNA)
        carrier.features.append(
            sbol3.SubComponent("https://example.org/part", roles=[role], role_integration=integration)
        )
        document = sbol3.Document()
        document.add(carrier)
        restored = sbol3.Document()
        restored.read_string(document.write_string(sbol3.TURTLE), sbol3.TURTLE)
        loaded = restored.find(carrier.identity).features[0]
        self.assertEqual(list(loaded.roles), [role])
        self.assertEqual(loaded.role_integration, integration)
