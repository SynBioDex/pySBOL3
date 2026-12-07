from __future__ import annotations

from collections.abc import MutableSequence
import math
from typing import Any

from . import *
# Feature is not exported
from .feature import Feature
from .typing import *
from ._typing import ListValue


class LocalSubComponent(Feature):
    """LocalSubComponent serves as a way to create a placeholder in more
    complex Components, such as a variable to be filled in later or a
    composite that exists only within the context of the parent
    Component.

    """

    types: ListValue[str]
    locations: ListValue[Location]

    def __init__(self, types: Union[str, list[str]],
                 *, locations: Union[Location, List[Location]] | None = None,
                 roles: List[str] | None = None, orientation: str | None = None,
                 name: str | None = None, description: str | None = None,
                 derived_from: List[str] | None = None,
                 generated_by: refobj_list_arg | None = None,
                 measures: List[SBOLObject] | None = None,
                 identity: str | None = None,
                 type_uri: str = SBOL_LOCAL_SUBCOMPONENT) -> None:
        super().__init__(identity=identity, type_uri=type_uri,
                         roles=roles, orientation=orientation, name=name,
                         description=description, derived_from=derived_from,
                         generated_by=generated_by, measures=measures)
        setattr(self, 'types', URIProperty(self, SBOL_TYPE, 1, math.inf, initial_value=types))
        setattr(self, 'locations', OwnedObject(
            self, SBOL_LOCATION, 0, math.inf,
            initial_value=locations,
            type_constraint=Location,
        ))

    def accept(self, visitor: Any) -> Any:
        """Invokes `visit_local_sub_component` on `visitor` with `self` as the
        only argument.

        :param visitor: The visitor instance
        :type visitor: Any
        :raises AttributeError: If visitor lacks a visit_local_sub_component
                                method
        :return: Whatever `visitor.visit_local_sub_component` returns
        :rtype: Any

        """
        return visitor.visit_local_sub_component(self)


def build_local_subcomponent(identity: str,
                             *, type_uri: str = SBOL_LOCAL_SUBCOMPONENT) -> SBOLObject:
    missing = PYSBOL3_MISSING
    obj = LocalSubComponent([missing], identity=identity, type_uri=type_uri)
    # Remove the placeholder values
    obj._properties[SBOL_TYPE] = []
    return obj


Document.register_builder(SBOL_LOCAL_SUBCOMPONENT, build_local_subcomponent)
