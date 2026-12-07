"""Types for the values exposed by SBOLObject's property wrappers."""

from __future__ import annotations

from collections.abc import Iterable, MutableSequence
from datetime import datetime
from typing import TYPE_CHECKING, Protocol, TypeAlias, TypeVar, Union

if TYPE_CHECKING:
    from .object import SBOLObject
    from .refobj_property import ReferencedObjectList, ReferencedURI

_Read_co = TypeVar('_Read_co', covariant=True)
_Write_contra = TypeVar('_Write_contra', contravariant=True)
_Item = TypeVar('_Item')


class _PropertyValue(Protocol[_Read_co, _Write_contra]):
    """Describe dynamic attribute access without installing a descriptor."""

    def __get__(self, instance: SBOLObject, owner: type[SBOLObject] | None = None) -> _Read_co:
        ...

    def __set__(self, instance: SBOLObject, value: _Write_contra) -> None:
        ...


ReferenceInput: TypeAlias = Union[str, 'SBOLObject']
Reference: TypeAlias = _PropertyValue['ReferencedURI | None', ReferenceInput]
ReferenceList: TypeAlias = _PropertyValue['ReferencedObjectList', Iterable[ReferenceInput]]
DateTimeValue: TypeAlias = _PropertyValue[datetime | None, datetime | str | None]


class ListValue(_PropertyValue[MutableSequence[_Item], Iterable[_Item]], Protocol[_Item]):
    """A mutable list property that can be replaced with an iterable."""
