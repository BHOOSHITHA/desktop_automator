from pydantic import BaseModel, Field
from typing import Optional

class ActionEntities(BaseModel):
    browser: Optional[str] = Field(description="Browser to use, if web action (e.g. Chrome, Edge).", default=None)
    target_url: Optional[str] = Field(description="URL to navigate to, if web action.", default=None)
    action: Optional[str] = Field(description="High-level operation, e.g., 'input_text', 'search', 'click', 'create_folder', 'open_app', etc.", default=None)
    value: Optional[str] = Field(description="Optional value associated with the action, like what to type or search.", default=None)
    target_path: Optional[str] = Field(description="File system path or target directory/filename for OS operations.", default=None)
    app_name: Optional[str] = Field(description="Name of the desktop application to open or interact with.", default=None)
    x_coord: Optional[int] = Field(description="X coordinate for UI actions.", default=None)
    y_coord: Optional[int] = Field(description="Y coordinate for UI actions.", default=None)

class IntentPayload(BaseModel):
    intent: str = Field(description="MUST be one of: 'web_action', 'os_action', 'ui_action', 'unknown'.")
    entities: ActionEntities = Field(description="Extracted parameters needed to execute the intent.")
    explanation: str = Field(description="Brief, internal explanation of how the LLM parsed this command.")
