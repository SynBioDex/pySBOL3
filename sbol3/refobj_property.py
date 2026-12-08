from __future__ import annotations

from collections.abc import Iterable
from typing import TYPE_CHECKING, Any, List, Optional, Union, overload

import rdflib

from . import *
from ._typing import ReferenceInput


class ReferencedURI(str):

    def __eq__(self, other: object) -> bool:
        return super().__eq__(other)

    def lookup(self) -> Identified | None:
        if hasattr(self, 'parent'):
            return self.parent.document.find(str(self))

        # TODO: Should the lack of a parent raise an error?
        return None


class ReferencedObjectMixin:

    def to_user(self, value: Any) -> ReferencedURI:
        result = ReferencedURI(str(value))
        if hasattr(self, 'property_owner'):
            parent = self.property_owner
            result.parent = parent
        return result

    @staticmethod
    def from_user(value: Any) -> rdflib.URIRef:
        if isinstance(value, SBOLObject):
            # see https://github.com/SynBioDex/pySBOL3/issues/357
            if value.identity is None:
                # The SBOLObject has an uninitialized identity
                msg = f'Cannot set reference to {value}.'
                msg += ' Object identity is uninitialized.'
                raise ValueError(msg)
            value = value.identity
        if not isinstance(value, str):
            raise TypeError(f'Expecting string, got {type(value)}')
        return rdflib.URIRef(value)

    def maybe_add_to_document(self, value: Any) -> None:
        # if not isinstance(value, TopLevel):
        #     return
        if hasattr(self, 'property_owner'):
            if self.property_owner and self.property_owner.document:
                try:
                    self.property_owner.document.add(value)
                except TypeError:
                    # Not an appropriate type to be added, ignore
                    pass


class ReferencedObjectSingleton(ReferencedObjectMixin, SingletonProperty):

    def __init__(self, property_owner: Any, property_uri: str,
                 lower_bound: int, upper_bound: int,
                 validation_rules: Optional[List] = None,
                 initial_value: ReferenceInput | None = None) -> None:
        super().__init__(property_owner, property_uri,
                         lower_bound, upper_bound, validation_rules)
        if initial_value is not None:
            self.set(initial_value)

    def set(self, value: Any) -> None:
        super().set(value)
        # See bug 184 - don't add to document
        # self.maybe_add_to_document(value)


class ReferencedObjectList(ReferencedObjectMixin, ListProperty[ReferencedURI]):

    if TYPE_CHECKING:
        # These inherited methods pass values through from_user(), which
        # accepts both SBOL objects and URI strings.
        def append(self, value: ReferenceInput, /) -> None:  # pylint: disable=arguments-differ
            ...

        def extend(self, values: Iterable[ReferenceInput], /) -> None:  # pylint: disable=arguments-differ
            ...

        def insert(self, index: int, value: ReferenceInput) -> None:
            ...

        @overload
        def __setitem__(self, key: int, value: ReferenceInput) -> None:
            ...

        @overload
        def __setitem__(self, key: slice, value: Iterable[ReferenceInput]) -> None:
            ...

        def __setitem__(self, key: int | slice, value: ReferenceInput | Iterable[ReferenceInput]) -> None:
            ...

    def __init__(self, property_owner: Any, property_uri: str,
                 lower_bound: int, upper_bound: int,
                 validation_rules: Optional[List] = None,
                 initial_value: ReferenceInput | Iterable[ReferenceInput] | None = None) -> None:
        super().__init__(property_owner, property_uri,
                         lower_bound, upper_bound, validation_rules)
        if initial_value is not None:
            # Cannot use 'Identified' here because it isn't defined yet
            if isinstance(initial_value, (str, SBOLObject)):
                # Wrap the singleton in a list
                initial_value = [initial_value]
            self.set(initial_value)

    # See bug 184 - don't add to document
    # def item_added(self, item: Any) -> None:
    #     self.maybe_add_to_document(item)


def ReferencedObject(property_owner: Any, property_uri: str,
                     lower_bound: int, upper_bound: Union[int, float],
                     validation_rules: Optional[List] = None,
                     initial_value: ReferenceInput | Iterable[ReferenceInput] | None = None
                     ) -> ReferencedObjectSingleton | ReferencedObjectList:
    if upper_bound == 1:
        return ReferencedObjectSingleton(property_owner, property_uri,
                                         lower_bound, upper_bound,
                                         validation_rules, initial_value)
    return ReferencedObjectList(property_owner, property_uri,
                                lower_bound, upper_bound,
                                validation_rules, initial_value)
