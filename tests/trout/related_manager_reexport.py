from django.db import models
from django.db.models.fields.related_descriptors import (
    ManyRelatedManager,
)
from django.db.models.fields.related_descriptors import RelatedManager as RelatedDescriptorsRelatedManager
from django.db.models.manager import ManyToManyRelatedManager, RelatedManager
from typing_extensions import assert_type


class Book(models.Model): ...


class BookTag(models.Model): ...


def check_related_manager_reexport(manager: RelatedDescriptorsRelatedManager[Book]) -> None:
    assert_type(manager, RelatedManager[Book])


def check_many_related_manager_reexport(
    manager: ManyRelatedManager[Book, BookTag],
    default_through: ManyRelatedManager[Book],
) -> None:
    assert_type(manager, ManyToManyRelatedManager[Book, BookTag])
    assert_type(default_through, ManyToManyRelatedManager[Book, models.Model])
