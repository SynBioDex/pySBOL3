from __future__ import annotations

import datetime
import math
from collections.abc import Iterable
from typing import Any, List, Optional, Union

from .constants import (PROV_ACTIVITY, PROV_AGENT, PROV_AGENTS,
                        PROV_ASSOCIATION, PROV_ENDED_AT_TIME, PROV_ENTITY,
                        PROV_INFORMED_BY, PROV_PLAN, PROV_PLANS,
                        PROV_QUALIFIED_ASSOCIATION, PROV_QUALIFIED_USAGE,
                        PROV_ROLES, PROV_STARTED_AT_TIME, PROV_USAGE,
                        PYSBOL3_MISSING, SBOL_TYPE)
from .custom import CustomIdentified, CustomTopLevel
from .datetime_property import DateTimeProperty
from .document import Document
from .identified import Identified
from .object import SBOLObject
from .ownedobject import OwnedObject
from .refobj_property import ReferencedObject
from .typing import refobj_list_arg
from .uri_property import URIProperty
from ._typing import DateTimeValue, ListValue, Reference, ReferenceList


class Usage(CustomIdentified):
    """How different entities are used in an prov:Activity is specified
    with the prov:Usage class, which is linked from an prov:Activity
    through the prov:Usage relationship. A prov:Usage is then linked
    to an prov:Entity through the prov:entity property URI and the
    prov:hadRole property species how the prov:Entity is used. When
    the prov:wasDerivedFrom property is used together with the full
    provenance described here, the entity pointed at by the
    prov:wasDerivedFrom property MUST be included in a prov:Usage.

    """

    entity: str | None
    roles: ListValue[str]

    def __init__(self, entity: str,
                 *, roles: str | list[str] | None = None,
                 name: str | None = None, description: str | None = None,
                 derived_from: List[str] | None = None,
                 generated_by: refobj_list_arg | None = None,
                 measures: List[SBOLObject] | None = None,
                 identity: str | None = None,
                 type_uri: str = PROV_USAGE) -> None:
        super().__init__(identity=identity, type_uri=type_uri,
                         name=name, description=description,
                         derived_from=derived_from, generated_by=generated_by,
                         measures=measures)
        setattr(self, 'entity', URIProperty(self, PROV_ENTITY, 1, 1, initial_value=entity))
        setattr(self, 'roles', URIProperty(self, PROV_ROLES, 0, math.inf, initial_value=roles))

    def accept(self, visitor: Any) -> Any:
        """Invokes `visit_usage` on `visitor` with `self` as the only
        argument.

        :param visitor: The visitor instance
        :type visitor: Any
        :raises AttributeError: If visitor lacks a visit_usage method
        :return: Whatever `visitor.visit_usage` returns
        :rtype: Any

        """
        return visitor.visit_usage(self)


def build_usage(identity: str, *, type_uri: str = PROV_USAGE) -> SBOLObject:
    obj = Usage(entity=PYSBOL3_MISSING, identity=identity, type_uri=type_uri)
    # Remove the placeholder values
    obj._properties[PROV_ENTITY] = []
    return obj


Document.register_builder(PROV_USAGE, build_usage)


class Agent(CustomTopLevel):
    """Examples of agents are a person, organization, or software
    tool. These agents should be annotated with additional
    information, such as software version, needed to be able to run
    the same prov:Activity again.

    """

    def __init__(self, identity: str,
                 *, namespace: str | None = None,
                 attachments: refobj_list_arg | None = None,
                 name: str | None = None, description: str | None = None,
                 derived_from: List[str] | None = None,
                 generated_by: refobj_list_arg | None = None,
                 measures: List[SBOLObject] | None = None,
                 type_uri: str = PROV_AGENT) -> None:
        super().__init__(identity=identity, type_uri=type_uri,
                         namespace=namespace,
                         attachments=attachments, name=name,
                         description=description, derived_from=derived_from,
                         generated_by=generated_by, measures=measures)

    def accept(self, visitor: Any) -> Any:
        """Invokes `visit_agent` on `visitor` with `self` as the only
        argument.

        :param visitor: The visitor instance
        :type visitor: Any
        :raises AttributeError: If visitor lacks a visit_agent method
        :return: Whatever `visitor.visit_agent` returns
        :rtype: Any

        """
        return visitor.visit_agent(self)


Document.register_builder(PROV_AGENT, Agent)


class Plan(CustomTopLevel):
    """The prov:Plan entity can be used as a place holder to describe the
    steps (for example scripts or lab protocols) taken when an
    prov:Agent is used in a particular prov:Activity.

    """

    def __init__(self, identity: str,
                 *, namespace: str | None = None,
                 attachments: refobj_list_arg | None = None,
                 name: str | None = None, description: str | None = None,
                 derived_from: List[str] | None = None,
                 generated_by: refobj_list_arg | None = None,
                 measures: List[SBOLObject] | None = None,
                 type_uri: str = PROV_PLAN) -> None:
        super().__init__(identity=identity, type_uri=type_uri,
                         namespace=namespace,
                         attachments=attachments, name=name,
                         description=description, derived_from=derived_from,
                         generated_by=generated_by, measures=measures)

    def accept(self, visitor: Any) -> Any:
        """Invokes `visit_plan` on `visitor` with `self` as the only argument.

        :param visitor: The visitor instance
        :type visitor: Any
        :raises AttributeError: If visitor lacks a visit_plan method
        :return: Whatever `visitor.visit_plan` returns
        :rtype: Any
        """
        return visitor.visit_plan(self)


Document.register_builder(PROV_PLAN, Plan)


class Association(CustomIdentified):
    """An prov:Association is linked to an prov:Agent through the
    prov:agent relationship. The prov:Association includes the
    prov:hadRole property to qualify the role of the prov:Agent in the
    prov:Activity.

    """

    roles: ListValue[str]
    plan: Reference
    agent: Reference

    def __init__(self, agent: Union[str, Identified],
                 *, roles: str | list[str] | None = None,
                 plan: Union[Identified, str] | None = None,
                 name: str | None = None, description: str | None = None,
                 derived_from: List[str] | None = None,
                 generated_by: refobj_list_arg | None = None,
                 measures: List[SBOLObject] | None = None,
                 identity: str | None = None,
                 type_uri: str = PROV_ASSOCIATION) -> None:
        super().__init__(identity=identity, type_uri=type_uri,
                         name=name, description=description,
                         derived_from=derived_from, generated_by=generated_by,
                         measures=measures)
        setattr(self, 'roles', URIProperty(self, PROV_ROLES, 0, math.inf, initial_value=roles))
        setattr(self, 'plan', ReferencedObject(self, PROV_PLANS, 0, 1, initial_value=plan))
        setattr(self, 'agent', ReferencedObject(self, PROV_AGENTS, 1, 1, initial_value=agent))

    def accept(self, visitor: Any) -> Any:
        """Invokes `visit_association` on `visitor` with `self` as the only
        argument.

        :param visitor: The visitor instance
        :type visitor: Any
        :raises AttributeError: If visitor lacks a visit_association method
        :return: Whatever `visitor.visit_association` returns
        :rtype: Any

        """
        return visitor.visit_association(self)


def build_association(identity: str,
                      *, type_uri: str = PROV_USAGE) -> SBOLObject:
    obj = Association(agent=PYSBOL3_MISSING, identity=identity,
                      type_uri=type_uri)
    # Remove the placeholder values
    obj._properties[PROV_AGENTS] = []
    return obj


Document.register_builder(PROV_ASSOCIATION, build_association)


class Activity(CustomTopLevel):
    """A generated prov:Entity is linked through a prov:wasGeneratedBy
    relationship to an prov:Activity, which is used to describe how
    different prov:Agents and other entities were used. An
    prov:Activity is linked through a prov:qualifiedAssociation to
    prov:Associations, to describe the role of agents, and is linked
    through prov:qualifiedUsage to prov:Usages to describe the role of
    other entities used as part of the activity. Moreover, each
    prov:Activity includes optional prov:startedAtTime and
    prov:endedAtTime properties. When using prov:Activity to capture
    how an entity was derived, it is expected that any additional
    information needed will be attached as annotations. This may
    include software settings or textual notes. Activities can also be
    linked together using the prov:wasInformedBy relationship to
    provide dependency without explicitly specifying start and end
    times.

    """

    types: ListValue[str]
    start_time: DateTimeValue
    end_time: DateTimeValue
    usage: ListValue[Usage]
    association: ListValue[Association]
    informed_by: ReferenceList

    def __init__(self, identity: str,
                 *, types: str | list[str] | None = None,
                 start_time: Union[str, datetime.datetime] | None = None,
                 end_time: Union[str, datetime.datetime] | None = None,
                 usage: Usage | Iterable[Usage] | None = None,
                 association: Association | Iterable[Association] | None = None,
                 informed_by: refobj_list_arg | None = None,
                 namespace: str | None = None,
                 attachments: refobj_list_arg | None = None,
                 name: str | None = None, description: str | None = None,
                 derived_from: List[str] | None = None,
                 generated_by: refobj_list_arg | None = None,
                 measures: List[SBOLObject] | None = None,
                 type_uri: str = PROV_ACTIVITY) -> None:
        super().__init__(identity=identity, type_uri=type_uri,
                         namespace=namespace,
                         attachments=attachments, name=name,
                         description=description, derived_from=derived_from,
                         generated_by=generated_by, measures=measures)
        setattr(self, 'types', URIProperty(self, SBOL_TYPE, 0, math.inf, initial_value=types))
        setattr(self, 'start_time', DateTimeProperty(
            self, PROV_STARTED_AT_TIME, 0, 1,
            initial_value=start_time,
        ))
        setattr(self, 'end_time', DateTimeProperty(self, PROV_ENDED_AT_TIME, 0, 1, initial_value=end_time))
        setattr(self, 'usage', OwnedObject(
            self, PROV_QUALIFIED_USAGE, 0, math.inf,
            initial_value=usage,
            type_constraint=Usage,
        ))
        setattr(self, 'association', OwnedObject(
            self, PROV_QUALIFIED_ASSOCIATION, 0, math.inf,
            initial_value=association,
            type_constraint=Association,
        ))
        setattr(self, 'informed_by', ReferencedObject(
            self, PROV_INFORMED_BY, 0, math.inf,
            initial_value=informed_by,
        ))

    def accept(self, visitor: Any) -> Any:
        """Invokes `visit_activity` on `visitor` with `self` as the only
        argument.

        :param visitor: The visitor instance
        :type visitor: Any
        :raises AttributeError: If visitor lacks a visit_activity method
        :return: Whatever `visitor.visit_activity` returns
        :rtype: Any

        """
        return visitor.visit_activity(self)


Document.register_builder(PROV_ACTIVITY, Activity)
