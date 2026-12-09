"""Filesystem adapter of the Model Setup Data store: one JSON file per run
under the workspace layout (SRS DSM-MDG req 19; DSM-DVE req 5)."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import List, Optional

from mdg.domain.model_setup_data import (
    InvalidModelSetupData,
    ModelSetupData,
    ModelSetupDataRecord,
    check_payload,
    payload_context,
)
from mdg.domain.workspace import Workspace
from mdg.ports.model_setup_data_store import IModelSetupDataStore

logger = logging.getLogger(__name__)


class FilesystemModelSetupDataStore(IModelSetupDataStore):
    """Saves and lists <workspace>/<project>/<platform>/<version>/<run_id>/<project>_<platform>_<version>.json."""

    def __init__(self, workspace: Workspace):
        self._workspace = workspace

    def save(self, data: ModelSetupData, run_id: str) -> Path:
        context = data.context
        path = self._workspace.model_setup_data_file(
            context.project.project_id, context.platform.platform_id, context.version.version_id, run_id
        )
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data.to_dict(), indent=2), encoding="utf-8")
        logger.info("model setup data: saved %s", path.name)
        return path

    def add(self, content: bytes, project_id: str, platform_id: str, version_id: str, run_id: str) -> ModelSetupDataRecord:
        payload = self._parse(content)
        check_payload(payload, project_id, platform_id, version_id)
        path = self._workspace.model_setup_data_file(project_id, platform_id, version_id, run_id)
        if not self._workspace.contains(path):
            raise InvalidModelSetupData("selection resolves outside the workspace")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        logger.info("model setup data: added %s as run %s", path.name, run_id)
        return ModelSetupDataRecord.from_payload(payload, run_id, project_id, platform_id, version_id, path)

    def add_in_own_context(self, content: bytes, run_id: str) -> ModelSetupDataRecord:
        project_id, platform_id, version_id = payload_context(self._parse(content))
        return self.add(content, project_id, platform_id, version_id, run_id)

    def list_all(self) -> List[ModelSetupDataRecord]:
        root = self._workspace.root
        if not root.is_dir():
            return []
        records = []
        # <root>/<project>/<platform>/<version>/<run_id>/<file>.json
        for path in sorted(root.glob("*/*/*/*/*.json")):
            run_dir = path.parent
            version_dir = run_dir.parent
            platform_dir = version_dir.parent
            ids = self._ids_of(path, run_dir.name, (platform_dir.parent.name, platform_dir.name, version_dir.name))
            if ids is None:
                continue
            record = self._read(path, run_dir.name, *ids)
            if record is not None:
                records.append(record)
        records.sort(key=lambda r: r.generated_at or "", reverse=True)
        return records

    def list(self, project_id: str, platform_id: str, version_id: str) -> List[ModelSetupDataRecord]:
        selection_dir = self._workspace.selection_dir(project_id, platform_id, version_id)
        if not selection_dir.is_dir():
            return []
        records = []
        for run_dir in sorted(selection_dir.iterdir()):
            path = self._workspace.model_setup_data_file(project_id, platform_id, version_id, run_dir.name)
            record = self._read(path, run_dir.name, project_id, platform_id, version_id)
            if record is not None:
                records.append(record)
        records.sort(key=lambda r: r.generated_at or "", reverse=True)
        return records

    def resolve(self, project_id: str, platform_id: str, version_id: str, run_id: str) -> Optional[Path]:
        path = self._workspace.model_setup_data_file(project_id, platform_id, version_id, run_id).resolve()
        if not self._workspace.contains(path):
            logger.warning("model setup data: %r resolves outside the workspace", run_id)
            return None
        return path if path.is_file() else None

    @staticmethod
    def _parse(content: bytes):
        try:
            return json.loads(content.decode("utf-8"))
        except ValueError as exc:
            raise InvalidModelSetupData("not a JSON file") from exc

    def _ids_of(self, path: Path, run_id: str, dir_ids):
        """The selection a stored file lies under: the ids its own context names
        when they lead back to it, else its directories' names; None for a file
        that is not where a run's file would be."""
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
            ids = payload_context(payload)
        except (OSError, ValueError):
            ids = None
        for candidate in (ids, dir_ids):
            if candidate is not None and self._workspace.model_setup_data_file(*candidate, run_id) == path:
                return candidate
        return None

    @staticmethod
    def _read(path: Path, run_id: str, project_id: str, platform_id: str, version_id: str) -> Optional[ModelSetupDataRecord]:
        """The listing record of one file, or None when the file is absent or unreadable."""
        if not path.is_file():
            return None
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            logger.warning("model setup data: skipping unreadable %s: %s", path, exc)
            return None
        record = ModelSetupDataRecord.from_payload(payload, run_id, project_id, platform_id, version_id, path)
        if record is None:
            logger.warning("model setup data: skipping %s, not a Model Setup Data file", path)
        return record
