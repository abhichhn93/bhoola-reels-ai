"""
Base Analyzer Class for BhoolaVibes Tracker
All analyzers inherit from this base class
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class BaseAnalyzer(ABC):
    """Base class for all content analyzers"""
    
    def __init__(self, config_manager):
        self.config = config_manager
        self.name = self.__class__.__name__
        self.enabled = self._check_enabled()
    
    def _check_enabled(self) -> bool:
        """Check if this analyzer is enabled in config"""
        analyzer_key = self.name.lower().replace('analyzer', '') + '_enabled'
        return self.config.is_analyzer_enabled(analyzer_key.replace('_enabled', ''))
    
    @abstractmethod
    async def analyze(self, reel_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Analyze a reel and return insights
        
        Args:
            reel_data: Reel metadata and content
            
        Returns:
            Analysis results or None if analysis fails
        """
        pass
    
    @abstractmethod
    def get_requirements(self) -> List[str]:
        """Return list of required packages for this analyzer"""
        pass
    
    def is_available(self) -> bool:
        """Check if analyzer dependencies are available"""
        try:
            requirements = self.get_requirements()
            for requirement in requirements:
                __import__(requirement)
            return True
        except ImportError:
            return False
    
    async def safe_analyze(self, reel_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Safely run analysis with error handling"""
        if not self.enabled:
            logger.debug(f"{self.name} is disabled")
            return None
        
        if not self.is_available():
            logger.warning(f"{self.name} dependencies not available")
            return None
        
        try:
            result = await self.analyze(reel_data)
            if result:
                result['analyzer'] = self.name
                result['timestamp'] = datetime.now().isoformat()
            return result
        except Exception as e:
            logger.error(f"Error in {self.name}: {e}")
            return None
