from __future__ import annotations

import math
from typing import Any

from . import *
# Feature is not exported
from .feature import Feature
from .location import Location
from .typing import *
from ._typing import ListValue


class SequenceFeature(Feature):

    locations: ListValue[Location]

    def __init__(self, locations: Union[Location, List[Location]],
                 *, roles: List[str] | None = None, orientation: str | None = None,
                 name: str | None = None, description: str | None = None,
                 derived_from: List[str] | None = None,
                 generated_by: refobj_list_arg | None = None,
                 measures: List[SBOLObject] | None = None,
                 identity: str | None = None,
                 type_uri: str = SBOL_SEQUENCE_FEATURE) -> None:
        super().__init__(identity=identity, type_uri=type_uri,
                         roles=roles, orientation=orientation, name=name,
                         description=description, derived_from=derived_from,
                         generated_by=generated_by, measures=measures)
        setattr(self, 'locations', OwnedObject(
            self, SBOL_LOCATION, 1, math.inf,
            type_constraint=Location,
            initial_value=locations,
        ))

    def accept(self, visitor: Any) -> Any:
        """Invokes `visit_sequence_feature` on `visitor` with `self` as the
        only argument.

        :param visitor: The visitor instance
        :type visitor: Any
        :raises AttributeError: If visitor lacks a visit_sequence_feature method
        :return: Whatever `visitor.visit_sequence_feature` returns
        :rtype: Any

        """
        return visitor.visit_sequence_feature(self)


def build_sequence_feature(identity: str,
                           *, type_uri: str = SBOL_SEQUENCE_FEATURE) -> SBOLObject:
    obj = SequenceFeature([EntireSequence(PYSBOL3_MISSING)],
                          identity=identity, type_uri=type_uri)
    # Remove the placeholder values
    obj._owned_objects[SBOL_LOCATION] = []
    return obj


Document.register_builder(SBOL_SEQUENCE_FEATURE, build_sequence_feature)
