"""
完整应用测试脚本
测试所有模块的集成功能
"""

from midnight_echo.emotion_analyzer import EmotionAnalyzer
from midnight_echo.memory_vault import MemoryVault
from midnight_echo.healing_generator import HealingGenerator
from midnight_echo.music_recommender import MusicRecommender
from midnight_echo.visual_effects import VisualEffects

def test_complete_workflow():
    """测试完整的工作流程"""
    print("🌙 午夜回响 - 完整功能测试")
    print("=" * 50)
    
    # 初始化所有组件
    analyzer = EmotionAnalyzer()
    vault = MemoryVault()
    generator = HealingGenerator()
    music_recommender = MusicRecommender()
    visual_effects = VisualEffects()
    
    print("✅ 所有组件初始化成功")
    
    # 测试情感分析
    test_text = "我今天感到很沮丧，工作上遇到了很多困难，感觉很无助"
    print(f"\n📝 测试文本: {test_text}")
    
    emotion_result = analyzer.analyze_emotion(test_text)
    print(f"🎭 情感分析结果:")
    print(f"   - 情感倾向: {emotion_result['sentiment']}")
    print(f"   - 主导情感: {emotion_result['dominant_emotion']}")
    print(f"   - 情感分数: {emotion_result['emotion_score']:.2f}")
    print(f"   - 关键词: {emotion_result['keywords']}")
    
    # 测试记忆存储
    memory_id = vault.store_memory(test_text, emotion_result, action="store")
    print(f"\n💾 记忆存储成功, ID: {memory_id}")
    
    # 测试疗愈路径生成
    healing_path = generator.generate_healing_path(emotion_result)
    print(f"\n🌟 疗愈路径生成:")
    print(f"   - 疗愈类型: {healing_path['type']}")
    print(f"   - 推荐音乐: {healing_path['music']['title']} - {healing_path['music']['artist']}")
    print(f"   - 预计时长: {healing_path['duration']}分钟")
    print(f"   - 视觉主题: {healing_path['visual']['theme']}")
    
    # 测试音乐推荐
    music_recommendations = music_recommender.get_music_recommendations_with_links(
        emotion_result['dominant_emotion'], 2
    )
    print(f"\n🎵 音乐推荐:")
    for i, music in enumerate(music_recommendations, 1):
        print(f"   {i}. {music['title']} - {music['artist']}")
        print(f"      类型: {music['genre']}, 心境: {music['mood']}")
        if 'links' in music:
            print(f"      YouTube: {music['links']['youtube']}")
    
    # 测试统计功能
    stats = vault.get_emotion_statistics()
    print(f"\n📊 情感统计:")
    print(f"   - 总记忆数: {stats['total_memories']}")
    print(f"   - 情感分布: {stats['emotions']}")
    print(f"   - 动作分布: {stats['actions']}")
    
    # 测试疗愈洞察
    insights = vault.get_healing_insights()
    print(f"\n🔍 疗愈洞察:")
    print(f"   - 总条目: {insights['total_entries']}")
    if insights['dominant_emotions']:
        print(f"   - 主导情感: {insights['dominant_emotions'][0]}")
    
    # 测试搜索功能
    search_results = vault.search_memories("困难")
    print(f"\n🔍 搜索结果 (关键词: 困难): {len(search_results)} 条")
    
    print(f"\n✅ 所有功能测试完成！")
    print("🎉 午夜回响应用已准备就绪")

def test_different_emotions():
    """测试不同情感的处理"""
    print("\n" + "=" * 50)
    print("🎭 测试不同情感类型")
    print("=" * 50)
    
    analyzer = EmotionAnalyzer()
    generator = HealingGenerator()
    
    test_cases = [
        ("我今天很开心，完成了一个重要项目", "积极情感"),
        ("我感到很愤怒，这太不公平了", "愤怒情感"),
        ("我有点焦虑，不知道明天会怎样", "焦虑情感"),
        ("我感到很孤独，没有人理解我", "孤独情感"),
        ("我很疲惫，什么都不想做", "疲惫情感")
    ]
    
    for text, emotion_type in test_cases:
        print(f"\n📝 {emotion_type}: {text}")
        
        emotion_result = analyzer.analyze_emotion(text)
        healing_path = generator.generate_healing_path(emotion_result)
        
        print(f"   🎭 分析结果: {emotion_result['dominant_emotion']} ({emotion_result['emotion_score']:.2f})")
        print(f"   🌟 疗愈类型: {healing_path['type']}")
        print(f"   🎵 推荐音乐: {healing_path['music']['title']}")
        print(f"   ⏱️ 疗愈时长: {healing_path['duration']}分钟")

def test_music_system():
    """测试音乐推荐系统"""
    print("\n" + "=" * 50)
    print("🎵 测试音乐推荐系统")
    print("=" * 50)
    
    music_recommender = MusicRecommender()
    
    emotions = ['sad', 'angry', 'anxious', 'lonely', 'happy']
    
    for emotion in emotions:
        print(f"\n😊 情感: {emotion}")
        recommendations = music_recommender.recommend_music(emotion, 2)
        
        for i, music in enumerate(recommendations, 1):
            print(f"   {i}. {music['title']} - {music['artist']}")
            print(f"      {music['description'][:50]}...")
    
    # 测试播放列表生成
    print(f"\n🎶 疗愈播放列表测试:")
    healing_types = ['deep_healing', 'calming', 'energizing']
    
    for healing_type in healing_types:
        playlist = music_recommender.get_playlist_for_healing(healing_type)
        print(f"   {healing_type}: {len(playlist)} 首歌曲")

def test_memory_management():
    """测试记忆管理功能"""
    print("\n" + "=" * 50)
    print("💾 测试记忆管理功能")
    print("=" * 50)
    
    vault = MemoryVault()
    analyzer = EmotionAnalyzer()
    
    # 创建测试记忆
    test_memories = [
        ("今天很开心，阳光很好", "store"),
        ("感到有点沮丧", "seal"),
        ("很愤怒，想要发泄", "release"),
        ("不想再记起这件事", "destroy")
    ]
    
    memory_ids = []
    for text, action in test_memories:
        emotion_result = analyzer.analyze_emotion(text)
        memory_id = vault.store_memory(text, emotion_result, action=action)
        memory_ids.append(memory_id)
        print(f"✅ 记忆已{action}: {text[:20]}...")
    
    # 测试检索功能
    print(f"\n📊 记忆统计:")
    stats = vault.get_emotion_statistics()
    print(f"   总记忆数: {stats['total_memories']}")
    print(f"   情感分布: {stats['emotions']}")
    print(f"   动作分布: {stats['actions']}")
    
    # 测试按情感检索
    sad_memories = vault.get_memories_by_emotion('sad')
    print(f"   悲伤记忆: {len(sad_memories)} 条")
    
    # 测试按动作检索
    sealed_memories = vault.get_memories_by_action('seal')
    print(f"   封存记忆: {len(sealed_memories)} 条")

if __name__ == "__main__":
    try:
        test_complete_workflow()
        test_different_emotions()
        test_music_system()
        test_memory_management()
        
        print("\n" + "🎉" * 20)
        print("🌙 午夜回响 - 所有测试通过！")
        print("应用已准备好为用户提供情感支持和疗愈服务")
        print("🎉" * 20)
        
    except Exception as e:
        print(f"\n❌ 测试过程中出现错误: {e}")
        import traceback
        traceback.print_exc()
