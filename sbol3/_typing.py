"""Types for the values exposed by SBOLObject's property wrappers."""

from __future__ import annotations

from collections.abc import Iterable, MutableSequence
from datetime import datetime
from typing import TYPE_CHECKING, Protocol, TypeAlias, TypeVar, Union

if TYPE_CHECKING:
    from .object import SBOLObject
    from .refobj_property import ReferencedObjectList, ReferencedURI

_Read = TypeVar('_Read', covariant=True)
_Write = TypeVar('_Write', contravariant=True)
_Item = TypeVar('_Item')


class _PropertyValue(Protocol[_Read, _Write]):
    """Describe dynamic attribute access without installing a descriptor."""

    def __get__(self, instance: SBOLObject, owner: type[SBOLObject] | None = None) -> _Read:
        ...

    def __set__(self, instance: SBOLObject, value: _Write) -> None:
        ...


ReferenceInput: TypeAlias = Union[str, 'SBOLObject']
Reference: TypeAlias = _PropertyValue['ReferencedURI | None', ReferenceInput]
ReferenceList: TypeAlias = _PropertyValue['ReferencedObjectList', Iterable[ReferenceInput]]
ListValue: TypeAlias = _PropertyValue[MutableSequence[_Item], Iterable[_Item]]
DateTimeValue: TypeAlias = _PropertyValue[datetime | None, datetime | str | None]
