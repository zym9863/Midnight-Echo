"""
记忆存储模块
用于存储和管理用户的记忆
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional
import uuid
import logging

logger = logging.getLogger(__name__)

class MemoryVault:
    """记忆保险库"""
    
    def __init__(self, vault_path: str = "data/memories.json"):
        """
        初始化记忆保险库
        
        Args:
            vault_path: 存储文件路径
        """
        self.vault_path = vault_path
        self.ensure_data_directory()
        self.memories = self.load_memories()
    
    def ensure_data_directory(self):
        """确保数据目录存在"""
        os.makedirs(os.path.dirname(self.vault_path), exist_ok=True)
    
    def load_memories(self) -> List[Dict]:
        """加载记忆数据"""
        try:
            if os.path.exists(self.vault_path):
                with open(self.vault_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"加载记忆数据失败: {e}")
        return []
    
    def save_memories(self):
        """保存记忆数据"""
        try:
            with open(self.vault_path, 'w', encoding='utf-8') as f:
                json.dump(self.memories, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"保存记忆数据失败: {e}")
    
    def store_memory(self, content: str, emotion_analysis: Dict, 
                    memory_type: str = "text", action: str = "store") -> str:
        """
        存储记忆
        
        Args:
            content: 记忆内容
            emotion_analysis: 情感分析结果
            memory_type: 记忆类型 (text, voice)
            action: 处理动作 (store, seal, destroy, release)
            
        Returns:
            记忆ID
        """
        memory_id = str(uuid.uuid4())
        
        memory = {
            'id': memory_id,
            'content': content,
            'type': memory_type,
            'action': action,
            'emotion_analysis': emotion_analysis,
            'timestamp': datetime.now().isoformat(),
            'status': 'active' if action == 'store' else action
        }
        
        self.memories.append(memory)
        self.save_memories()
        
        logger.info(f"记忆已存储: {memory_id}, 动作: {action}")
        return memory_id
    
    def get_memory(self, memory_id: str) -> Optional[Dict]:
        """获取特定记忆"""
        for memory in self.memories:
            if memory['id'] == memory_id:
                return memory
        return None
    
    def get_memories_by_emotion(self, emotion: str, limit: int = 10) -> List[Dict]:
        """根据情感获取记忆"""
        filtered_memories = []
        for memory in self.memories:
            if memory['emotion_analysis']['dominant_emotion'] == emotion:
                filtered_memories.append(memory)
        
        # 按时间排序，最新的在前
        filtered_memories.sort(key=lambda x: x['timestamp'], reverse=True)
        return filtered_memories[:limit]
    
    def get_recent_memories(self, limit: int = 10) -> List[Dict]:
        """获取最近的记忆"""
        sorted_memories = sorted(self.memories, key=lambda x: x['timestamp'], reverse=True)
        return sorted_memories[:limit]
    
    def get_memories_by_action(self, action: str) -> List[Dict]:
        """根据处理动作获取记忆"""
        return [memory for memory in self.memories if memory['action'] == action]
    
    def update_memory_status(self, memory_id: str, new_status: str) -> bool:
        """更新记忆状态"""
        for memory in self.memories:
            if memory['id'] == memory_id:
                memory['status'] = new_status
                memory['updated_at'] = datetime.now().isoformat()
                self.save_memories()
                return True
        return False
    
    def delete_memory(self, memory_id: str) -> bool:
        """删除记忆"""
        for i, memory in enumerate(self.memories):
            if memory['id'] == memory_id:
                del self.memories[i]
                self.save_memories()
                return True
        return False
    
    def get_emotion_statistics(self) -> Dict:
        """获取情感统计"""
        stats = {
            'total_memories': len(self.memories),
            'emotions': {},
            'actions': {},
            'recent_trend': []
        }
        
        # 情感统计
        for memory in self.memories:
            emotion = memory['emotion_analysis']['dominant_emotion']
            stats['emotions'][emotion] = stats['emotions'].get(emotion, 0) + 1
        
        # 动作统计
        for memory in self.memories:
            action = memory['action']
            stats['actions'][action] = stats['actions'].get(action, 0) + 1
        
        # 最近趋势（最近7天）
        from datetime import datetime, timedelta
        week_ago = datetime.now() - timedelta(days=7)
        
        recent_memories = [
            memory for memory in self.memories
            if datetime.fromisoformat(memory['timestamp']) > week_ago
        ]
        
        daily_emotions = {}
        for memory in recent_memories:
            date = datetime.fromisoformat(memory['timestamp']).date().isoformat()
            emotion = memory['emotion_analysis']['dominant_emotion']
            
            if date not in daily_emotions:
                daily_emotions[date] = {}
            daily_emotions[date][emotion] = daily_emotions[date].get(emotion, 0) + 1
        
        stats['recent_trend'] = daily_emotions
        
        return stats
    
    def search_memories(self, query: str, limit: int = 10) -> List[Dict]:
        """搜索记忆"""
        query = query.lower()
        matching_memories = []
        
        for memory in self.memories:
            content = memory['content'].lower()
            keywords = memory['emotion_analysis'].get('keywords', [])
            
            # 在内容中搜索
            if query in content:
                matching_memories.append(memory)
                continue
            
            # 在关键词中搜索
            for keyword in keywords:
                if query in keyword.lower():
                    matching_memories.append(memory)
                    break
        
        # 按时间排序
        matching_memories.sort(key=lambda x: x['timestamp'], reverse=True)
        return matching_memories[:limit]
    
    def export_memories(self, export_path: str = None) -> str:
        """导出记忆数据"""
        if export_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_path = f"data/memories_export_{timestamp}.json"
        
        try:
            with open(export_path, 'w', encoding='utf-8') as f:
                json.dump(self.memories, f, ensure_ascii=False, indent=2)
            return export_path
        except Exception as e:
            logger.error(f"导出记忆数据失败: {e}")
            return ""
    
    def get_healing_insights(self) -> Dict:
        """获取疗愈洞察"""
        if not self.memories:
            return {
                'message': '还没有记忆数据，开始记录你的想法吧！',
                'suggestions': []
            }
        
        stats = self.get_emotion_statistics()
        insights = {
            'total_entries': stats['total_memories'],
            'dominant_emotions': [],
            'healing_progress': {},
            'suggestions': []
        }
        
        # 找出主导情感
        if stats['emotions']:
            sorted_emotions = sorted(stats['emotions'].items(), key=lambda x: x[1], reverse=True)
            insights['dominant_emotions'] = sorted_emotions[:3]
        
        # 疗愈进度分析
        positive_emotions = ['happy', 'joy', 'trust', 'anticipation']
        negative_emotions = ['sad', 'angry', 'fear', 'disgust']
        
        positive_count = sum(stats['emotions'].get(emotion, 0) for emotion in positive_emotions)
        negative_count = sum(stats['emotions'].get(emotion, 0) for emotion in negative_emotions)
        
        if positive_count + negative_count > 0:
            positive_ratio = positive_count / (positive_count + negative_count)
            insights['healing_progress'] = {
                'positive_ratio': positive_ratio,
                'trend': 'improving' if positive_ratio > 0.5 else 'needs_attention'
            }
        
        # 生成建议
        if negative_count > positive_count:
            insights['suggestions'].append("考虑尝试一些放松技巧，如深呼吸或冥想")
            insights['suggestions'].append("记录一些积极的想法和感激的事情")
        
        if stats['emotions'].get('anxious', 0) > 2:
            insights['suggestions'].append("焦虑情绪较多，建议进行规律运动或寻求专业帮助")
        
        return insights
