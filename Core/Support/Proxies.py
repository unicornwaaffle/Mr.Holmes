# ORIGINAL CREATOR: Luca Garofalo (Lucksi)
# AUTHOR: Luca Garofalo (Lucksi)
# Enhanced by: Proxy Manager v2
# Copyright (C) 2021-2024 Lucksi <lukege287@gmail.com>
# License: GNU General Public License v3.0

import random
import time
import requests
from configparser import ConfigParser
from collections import deque


class ProxyManager:
    """Enhanced proxy manager with rotation, validation, and fallback"""

    def __init__(self):
        self.nomefile = "Configuration/Configuration.ini"
        self.Parser = ConfigParser()
        self.Parser.read(self.nomefile)
        self.Proxy_file = self.Parser.get("Settings", "Proxy_List", fallback="Proxies/Proxy_list.txt")
        
        # Load and parse proxies
        self.all_proxies = self._load_proxies()
        self.working_proxies = deque(self.all_proxies)  # For rotation
        self.failed_proxies = set()
        self.current_proxy_index = random.randint(0, len(self.all_proxies) - 1) if self.all_proxies else 0
        self.validation_timeout = 5  # seconds
        self.request_timeout = 20  # seconds
        self.max_retries = 3
        self.retry_delay = 1  # seconds between retries
        
    def _load_proxies(self):
        """Load proxies from file and return formatted list"""
        try:
            with open(self.Proxy_file, "r", encoding="utf-8") as f:
                proxies = [line.strip() for line in f if line.strip()]
            return proxies if proxies else []
        except Exception as e:
            print(f"[!] Error loading proxies: {e}")
            return []
    
    def _format_proxy(self, proxy_str):
        """Format proxy string to dictionary format"""
        try:
            if "://" in proxy_str:
                return {
                    'http': proxy_str,
                    'https': proxy_str,
                }
            else:
                return {
                    'http': f"http://{proxy_str}",
                    'https': f"https://{proxy_str}",
                }
        except:
            return None
    
    def _validate_proxy(self, proxy_str):
        """Validate if proxy is working with timeout"""
        try:
            proxy_dict = self._format_proxy(proxy_str)
            if not proxy_dict:
                return False
            
            # Test proxy with timeout
            response = requests.get(
                "http://ip-api.com/json/",
                proxies=proxy_dict,
                timeout=self.validation_timeout,
                allow_redirects=True
            )
            return response.status_code == 200
        except Exception as e:
            return False
    
    def get_proxy(self):
        """Get next working proxy with rotation"""
        if not self.all_proxies:
            return None
        
        # Rotate through proxies
        proxy_str = self.all_proxies[self.current_proxy_index]
        self.current_proxy_index = (self.current_proxy_index + 1) % len(self.all_proxies)
        
        return self._format_proxy(proxy_str)
    
    def get_proxy_ip(self):
        """Get just the IP address of current proxy"""
        if not self.all_proxies:
            return "None"
        
        proxy_str = self.all_proxies[self.current_proxy_index]
        return proxy_str.split(":")[0]
    
    def get_best_proxy(self, validate=False):
        """Get best working proxy with optional validation"""
        if not self.all_proxies:
            return None
        
        if validate and len(self.working_proxies) == 0:
            # Try to find any working proxy
            for proxy_str in self.all_proxies:
                if proxy_str not in self.failed_proxies and self._validate_proxy(proxy_str):
                    self.working_proxies.append(proxy_str)
                    break
        
        if self.working_proxies:
            proxy_str = self.working_proxies.popleft()
            self.working_proxies.append(proxy_str)
            return self._format_proxy(proxy_str)
        
        # Fallback to random proxy
        return self.get_proxy()
    
    def mark_proxy_failed(self, proxy_str):
        """Mark proxy as failed for rotation"""
        self.failed_proxies.add(proxy_str)
    
    def get_random_proxy(self):
        """Get random working proxy"""
        if not self.all_proxies:
            return None
        
        working = [p for p in self.all_proxies if p not in self.failed_proxies]
        if not working:
            working = self.all_proxies
        
        proxy_str = random.choice(working)
        return self._format_proxy(proxy_str)
    
    def reset_failed_proxies(self):
        """Reset failed proxies list"""
        self.failed_proxies.clear()
    
    def get_proxy_count(self):
        """Get total number of proxies"""
        return len(self.all_proxies)
    
    def get_working_proxy_count(self):
        """Get number of working proxies"""
        return len(self.all_proxies) - len(self.failed_proxies)


# Initialize manager
proxy_manager = ProxyManager()


# Legacy interface for backwards compatibility
class proxy:

    nomefile = "Configuration/Configuration.ini"
    Parser = ConfigParser()
    Parser.read(nomefile)
    Proxy_file = Parser.get("Settings", "Proxy_List", fallback="Proxies/Proxy_list.txt")
    
    try:
        with open(Proxy_file, "r", encoding="utf-8") as f:
            value = [line.strip() for line in f if line.strip()]
        
        if value:
            choice1 = random.choice(value)
            choice2 = choice1.split(":", 1)
            choice3 = choice2[0]
            final_proxis = {
                'http': f"http://{choice1}",
                'https': f"https://{choice1}",
            }
        else:
            choice3 = "None"
            final_proxis = None
    except:
        choice3 = "None"
        final_proxis = None
