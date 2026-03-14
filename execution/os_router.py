import os
import shutil
import subprocess
from core.schemas import ActionEntities
from utils.logger import get_logger

logger = get_logger("OSRouter")

class OSRouter:
    def execute(self, entities: ActionEntities) -> bool:
        action = entities.action
        logger.info(f"Executing OS action: {action}")
        
        try:
            if action == "create_folder":
                target_path = entities.target_path
                if target_path:
                    os.makedirs(target_path, exist_ok=True)
                    logger.info(f"Created folder: {target_path}")
                    return True
            elif action == "open_app":
                app_name = entities.app_name
                if app_name:
                    # Windows app opening (e.g. 'calc', 'notepad')
                    subprocess.Popen(app_name, shell=True)
                    logger.info(f"Opened app: {app_name}")
                    return True
            elif action == "create_file":
                target_path = entities.target_path
                value = entities.value or ""
                if target_path:
                    with open(target_path, "w") as f:
                        f.write(value)
                    logger.info(f"Created file: {target_path}")
                    return True
                    
            logger.warning(f"Unsupported or missing parameters for OS action: {action} with entities: {entities}")
            return False
            
        except Exception as e:
            logger.error(f"Failed to execute OS action: {e}")
            return False
