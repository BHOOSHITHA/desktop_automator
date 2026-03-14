import pyautogui
import time
from core.schemas import ActionEntities
from utils.logger import get_logger

logger = get_logger("UIRouter")

class UIRouter:
    def execute(self, entities: ActionEntities) -> bool:
        action = entities.action
        logger.info(f"Executing UI action: {action}")
        
        try:
            if action == "click":
                x, y = entities.x_coord, entities.y_coord
                if x is not None and y is not None:
                    pyautogui.click(x, y)
                    logger.info(f"Clicked at ({x}, {y})")
                    return True
                else:
                    # Fallback click current position
                    pyautogui.click()
                    return True
            elif action == "type":
                value = entities.value
                if value:
                    pyautogui.write(value, interval=0.05)
                    logger.info(f"Typed: {value}")
                    return True
            elif action == "press":
                value = entities.value
                if value:
                    pyautogui.press(value)
                    logger.info(f"Pressed: {value}")
                    return True
            elif action == "scroll":
                # Basic scroll down
                pyautogui.scroll(-500)
                return True
            
            logger.warning(f"Unsupported UI action: {action}")
            return False
        except Exception as e:
            logger.error(f"Failed to execute UI action: {e}")
            return False
