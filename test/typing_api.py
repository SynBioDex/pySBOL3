"""Static contract for the shipped pySBOL3 type information."""

from collections.abc import MutableSequence
from datetime import datetime
from typing import assert_type

import sbol3
from sbol3.refobj_property import ReferencedURI


def check_document(document: sbol3.Document) -> None:
    component = sbol3.Component('https://example.org/design', sbol3.SBO_DNA)
    collection = sbol3.Collection('https://example.org/catalog', members=[component])
    assert_type(document.add(component), sbol3.Component)
    assert_type(document.add((collection,)), tuple[sbol3.Collection])
    assert_type(list(document), list[sbol3.TopLevel])
    assert_type(document.find(component.identity), sbol3.Identified | None)
    assert_type(component.display_id, str | None)

    component.roles = ('https://example.org/role',)
    assert_type(component.roles, MutableSequence[str])
    assert_type(collection.members[0], ReferencedURI)
    assert_type(collection.members[0].lookup(), sbol3.Identified | None)
    collection.members = [component.identity, component]
    collection.members.append(component)
    collection.members.extend([component])
    collection.members[0] = component

    part = sbol3.Component('https://example.org/part', sbol3.SBO_DNA)
    feature = sbol3.SubComponent(part)
    component.features = [feature]
    assert_type(component.features[0], sbol3.Feature)
    feature.instance_of = part
    assert_type(feature.instance_of, ReferencedURI | None)
    assert_type(feature.locations[0], sbol3.Location)
    assert_type(sbol3.Sequence('https://example.org/seq').elements, str | None)


def check_provenance(activity: sbol3.Activity, implementation: sbol3.Implementation) -> None:
    activity.informed_by = ['https://example.org/prior']
    assert_type(activity.informed_by[0], ReferencedURI)
    assert_type(activity.usage[0], sbol3.Usage)
    assert_type(activity.association[0].plan, ReferencedURI | None)
    activity.end_time = '2020-01-01T00:00:00Z'
    assert_type(activity.end_time, datetime | None)
    implementation.generated_by.append(activity)
    assert_type(implementation.built, ReferencedURI | None)
