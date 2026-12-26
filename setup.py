from pathlib import Path

from setuptools import setup
from setuptools.command.build_py import build_py


class BuildWithSchemas(build_py):
    """Bundle the published contracts without maintaining copies in the source tree."""

    def build_package_data(self):
        super().build_package_data()
        schemas = [*Path().glob("*.schema.json"), Path("pilot/customer_execution_attestation.schema.json")]
        for path in schemas:
            self.copy_file(str(path), str(Path(self.build_lib) / "actionboundary" / path.name))


setup(cmdclass={"build_py": BuildWithSchemas})
