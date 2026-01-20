"""
Analyzer Manager - Coordinates all analyzers
"""

from typing import Dict, Any, List, Optional
import logging
from .basic_analyzer import BasicAnalyzer
from .audio_analyzer import AudioAnalyzer
from .visual_analyzer import VisualAnalyzer

logger = logging.getLogger(__name__)

class AnalyzerManager:
    """Manages and coordinates all content analyzers"""
    
    def __init__(self, config_manager):
        self.config = config_manager
        self.analyzers = self._initialize_analyzers()
    
    def _initialize_analyzers(self) -> List:
        """Initialize all available analyzers"""
        analyzers = []
        
        # Phase 1: Always available
        analyzers.append(BasicAnalyzer(self.config))
        
        # Phase 2+: Only if enabled and dependencies available
        audio_analyzer = AudioAnalyzer(self.config)
        if audio_analyzer.enabled and audio_analyzer.is_available():
            analyzers.append(audio_analyzer)
        
        visual_analyzer = VisualAnalyzer(self.config)
        if visual_analyzer.enabled and visual_analyzer.is_available():
            analyzers.append(visual_analyzer)
        
        logger.info(f"Initialized {len(analyzers)} analyzers")
        for analyzer in analyzers:
            logger.info(f"  ✅ {analyzer.name}")
        
        return analyzers
    
    async def analyze_reel(self, reel_data: Dict[str, Any]) -> Dict[str, Any]:
        """Run all available analyzers on a reel"""
        results = {
            "timestamp": reel_data.get('timestamp'),
            "reel_id": reel_data.get('reel_id'),
            "analyzers_run": [],
            "analysis_results": {}
        }
        
        for analyzer in self.analyzers:
            try:
                logger.info(f"Running {analyzer.name}...")
                result = await analyzer.safe_analyze(reel_data)
                
                if result:
                    results["analyzers_run"].append(analyzer.name)
                    results["analysis_results"][analyzer.name.lower()] = result
                    logger.info(f"✅ {analyzer.name} completed")
                else:
                    logger.warning(f"⚠️ {analyzer.name} returned no results")
                    
            except Exception as e:
                logger.error(f"❌ {analyzer.name} failed: {e}")
        
        logger.info(f"Analysis complete: {len(results['analyzers_run'])} analyzers successful")
        return results
    
    def get_analyzer_status(self) -> Dict[str, Dict[str, Any]]:
        """Get status of all analyzers"""
        status = {}
        
        for analyzer in self.analyzers:
            status[analyzer.name] = {
                "enabled": analyzer.enabled,
                "available": analyzer.is_available(),
                "requirements": analyzer.get_requirements()
            }
        
        return status
