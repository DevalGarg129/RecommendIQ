from bot.handlers.roadmap_data import ROADMAPS

class TopicRecommender:

    @staticmethod
    def get_topic_response(topic: str) -> str:
        topic = topic.lower()
        for category in ROADMAPS.values():
            if topic in category:
                return f"Here are some resources for {topic}:\n\n" + "\n".join(category[topic])
        return "Sorry, I don't have resources for that topic yet. Please try another one!"  
    
