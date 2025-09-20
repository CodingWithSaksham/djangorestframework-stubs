from rest_framework import authentication as authentication
from rest_framework import decorators as decorators
from rest_framework import exceptions as exceptions
from rest_framework import fields as fields
from rest_framework import filters as filters
from rest_framework import generics as generics
from rest_framework import metadata as metadata
from rest_framework import pagination as pagination
from rest_framework import parsers as parsers
from rest_framework import permissions as permissions
from rest_framework import relations as relations
from rest_framework import renderers as renderers
from rest_framework import request as request
from rest_framework import response as response
from rest_framework import reverse as reverse
from rest_framework import serializers as serializers
from rest_framework import settings as settings
from rest_framework import status as status
from rest_framework import throttling as throttling
from rest_framework import urls as urls
from rest_framework import utils as utils
from rest_framework import validators as validators
from rest_framework import views as views
from rest_framework import viewsets as viewsets
from rest_framework.mixins import CreateModelMixin as CreateModelMixin
from rest_framework.mixins import DestroyModelMixin as DestroyModelMixin
from rest_framework.mixins import ListModelMixin as ListModelMixin
from rest_framework.mixins import RetrieveModelMixin as RetrieveModelMixin
from rest_framework.mixins import UpdateModelMixin as UpdateModelMixin
from rest_framework.serializers import ModelSerializer as ModelSerializer
from rest_framework.serializers import Serializer as Serializer
from rest_framework.views import APIView as APIView
from rest_framework.viewsets import ViewSet as ViewSet

# Basic module attributes
__title__: str
__version__: str
__author__: str
__license__: str
__copyright__: str
VERSION: str
HTTP_HEADER_ENCODING: str
ISO_8601: str
default_app_config: str

class RemovedInDRF317Warning(PendingDeprecationWarning): ...
