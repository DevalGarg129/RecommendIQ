"""Nested roadmap and recommendation menu data."""

RECOMMENDATION_TOPICS = {
    "dsa": {
        "label": "Data Structures & Algorithms",
        "description": "Learn the patterns and data structures used to solve algorithmic problems.",
        "subtopics": {
            "arrays": {
                "label": "Arrays",
                "description": "Master array patterns, indexing, and sliding window techniques.",
                "resources": [
                    "Two Sum",
                    "Kadane's Algorithm",
                    "Prefix Sum Patterns",
                ],
            },
            "strings": {
                "label": "Strings",
                "description": "Build strong string manipulation and pattern-matching skills.",
                "resources": [
                    "Palindrome Check",
                    "KMP Algorithm",
                    "Sliding Window for Substrings",
                ],
            },
            "linked_lists": {
                "label": "Linked Lists",
                "description": "Understand linked list traversal, reversal, and cycle detection.",
                "resources": [
                    "Reverse Linked List",
                    "Merge Two Sorted Lists",
                    "Detect Cycle in a Linked List",
                ],
            },
            "trees": {
                "label": "Trees",
                "description": "Practice binary tree traversal, recursion, and tree-based search patterns.",
                "resources": [
                    "Binary Tree Inorder Traversal",
                    "Lowest Common Ancestor",
                    "Balanced Binary Tree",
                ],
            },
            "graphs": {
                "label": "Graphs",
                "description": "Learn graph traversal, search, and shortest-path algorithms.",
                "resources": [
                    "Breadth-First Search (BFS)",
                    "Depth-First Search (DFS)",
                    "Dijkstra's Algorithm",
                ],
            },
        },
    },
    "system_design": {
        "label": "System Design",
        "description": "Design scalable systems with reliable architecture and operational patterns.",
        "subtopics": {
            "load_balancing": {
                "label": "Load Balancing",
                "description": "Distribute traffic and avoid single points of failure.",
                "resources": [
                    "Round Robin Load Balancer",
                    "Health Checks",
                    "Sticky Sessions",
                ],
            },
            "caching": {
                "label": "Caching",
                "description": "Improve response times with effective caching strategies.",
                "resources": [
                    "Cache Invalidation",
                    "Redis Basics",
                    "Cache Aside Pattern",
                ],
            },
            "databases": {
                "label": "Databases",
                "description": "Choose the right storage layer for scale, consistency, and performance.",
                "resources": [
                    "Relational vs NoSQL",
                    "Indexes and Query Plans",
                    "Database Sharding",
                ],
            },
            "microservices": {
                "label": "Microservices",
                "description": "Build independent services that integrate reliably.",
                "resources": [
                    "API Gateway",
                    "Service Discovery",
                    "Event-Driven Architecture",
                ],
            },
        },
    },
    "machine_learning": {
        "label": "Machine Learning",
        "description": "Build prediction pipelines and learn the fundamentals of data-driven models.",
        "subtopics": {
            "python_basics": {
                "label": "Python Basics",
                "description": "Strengthen your Python foundation for ML workflows.",
                "resources": [
                    "Python Data Structures",
                    "Functions and Iterators",
                    "File I/O",
                ],
            },
            "numpy_pandas": {
                "label": "NumPy & Pandas",
                "description": "Manipulate data efficiently using Python's data science stack.",
                "resources": [
                    "NumPy Array Operations",
                    "Pandas DataFrames",
                    "Data Cleaning Patterns",
                ],
            },
            "scikit_learn": {
                "label": "Scikit-learn",
                "description": "Train, validate, and evaluate models with sklearn utilities.",
                "resources": [
                    "Train/Test Split",
                    "Model Evaluation Metrics",
                    "Pipeline Abstractions",
                ],
            },
            "regression": {
                "label": "Regression",
                "description": "Understand linear models and prediction accuracy.",
                "resources": [
                    "Linear Regression",
                    "Regularization",
                    "Feature Engineering",
                ],
            },
        },
    },
}

MAIN_MENU_OPTIONS = [
    ("1", "dsa"),
    ("2", "system_design"),
    ("3", "machine_learning"),
]

MENU_HINTS = {
    "main": "Reply with the option number or topic name (for example 1 or DSA).",
    "category": "Reply with the option number or subtopic name (for example 3 or Linked Lists).",
}
