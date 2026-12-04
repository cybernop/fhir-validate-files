from pathlib import Path

from fhir_tools_core.model.ig_list import IgList
from fhir_tools_core.model.io import json, xml
from fhir_tools_core.model.package_feed import PackageFeed
from fhir_tools_core.model.package_list import PackageList


def package_list(file: Path):
    _ = json.read(file, PackageList)


def package_feed(file: Path):
    _ = xml.read(file, PackageFeed)


def ig_list(file: Path):
    _ = json.read(file, IgList)
