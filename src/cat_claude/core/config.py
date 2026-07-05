import os
from pathlib import Path
from typing import Literal

from pydantic import BaseModel
from dotenv import load_dotenv

_DEFAULT_CONFIG_PATH = Path("~/.cat/config.toml")


class catConfig(BaseModel):
    """应用配置， 按优先级合并：默认 -> tool -> .env -> env vars """
    host: str = "127.0.0.1"                                                                                          
    port: int = 7437                                                                                                                    
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"                                                           
    log_file: str | None = None 


def get_config() -> catConfig:                                                                                          
    """加载配置，按优先级合并"""                                                                                                        
    # 1. 先加载 .env（不覆盖已有环境变量）                                                                                      
    load_dotenv(".env", override=False)                                                                
                                                                                                                                        
    # 2. 尝试读取 TOML 配置文件                                                                                                         
    config = catConfig()                                                                                                               
    config_path = Path(os.environ.get("CAT_CONFIG", _DEFAULT_CONFIG_PATH)).expanduser()                                                
    if config_path.exists():                                                                                                            
        import tomllib                                                                                                                  
        with open(config_path, "rb") as f:                                                                                              
            data = tomllib.load(f)                                                                                                      
        _apply_toml(config, data)                                                                                                       
                                                                                                                                        
    # 3. 环境变量覆盖（KAMA_HOST, KAMA_PORT 等）                                                                                        
    _apply_env(config)                                                                                                                  
                                                                                                                                        
    return config
    
def _apply_toml(config: catConfig, data: dict) -> None:                                                                                
    """把 TOML 里的值填到 config 上"""                                                                                                  
    for key, value in data.items():                                                                                                     
        if hasattr(config, key):                                                                                                        
            setattr(config, key, value)  

def _apply_env(config: catConfig) -> None:                                                     
    """环境变量覆盖，格式：KAMA_HOST, KAMA_PORT 等"""                                                                                   
    env_map = {                                                                                                                         
        "CAT_HOST": "host",                                                                                                            
        "CAT_PORT": "port",                                                                                                            
        "CAT_LOG_LEVEL": "log_level",                                                                                                  
        "KAMA_LOG_FILE": "log_file",                                                                                                    
    }                                                                                                                                   
    for env_key, attr in env_map.items():
        raw = os.environ.get(env_key)
        if raw is not None:
            value: str | int = raw
            if attr == "port":
                value = int(raw)
            setattr(config, attr, value)