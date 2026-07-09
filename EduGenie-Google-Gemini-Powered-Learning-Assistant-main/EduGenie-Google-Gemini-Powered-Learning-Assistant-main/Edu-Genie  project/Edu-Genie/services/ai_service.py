import json
import random
from groq import Groq
from config import settings

try:
    if settings.GROQ_API_KEY:
        _client = Groq(api_key=settings.GROQ_API_KEY)
        HAS_AI = True
    else:
        HAS_AI = False
except Exception:
    HAS_AI = False

DEFAULT_MODEL = "llama-3.3-70b-versatile"


class EduGenieAI:
    @staticmethod
    def _generate(prompt: str, temperature: float = 0.7, max_tokens: int = 2048, model_name: str = DEFAULT_MODEL) -> str:
        if HAS_AI:
            try:
                response = _client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": "You are EduGenie, a premium AI educational assistant."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=temperature,
                    max_tokens=max_tokens,
                )
                return response.choices[0].message.content
            except Exception as e:
                print(f"Groq API Error: {e}. Falling back to mock...")
        return EduGenieAI._get_mock_response(prompt)

    @staticmethod
    def chat(prompt: str, history: list = None, temperature: float = 0.7, model_name: str = DEFAULT_MODEL) -> str:
        messages = [{"role": "system", "content": "You are EduGenie, a premium AI educational assistant. Explain clearly using detailed Markdown."}]
        if history:
            for item in history[-6:]:
                role = "user" if item.get("role") == "user" else "assistant"
                messages.append({"role": role, "content": item.get("text", "")})
        messages.append({"role": "user", "content": prompt})
        if HAS_AI:
            try:
                response = _client.chat.completions.create(
                    model=model_name,
                    messages=messages,
                    temperature=temperature,
                    max_tokens=2048,
                )
                return response.choices[0].message.content
            except Exception as e:
                print(f"Groq API Error: {e}. Falling back to mock...")
        return EduGenieAI._get_mock_response(prompt)

    @staticmethod
    def explain_concept(concept: str, level: str, temperature: float = 0.7, model_name: str = DEFAULT_MODEL) -> str:
        prompt = f"""You are an elite educator. Explain the concept of '{concept}' at a '{level}' level.
        Structure your response with:
        1. **Simple Analogy**: Use a visual, relatable analogy.
        2. **Core Explanation**: Clear breakdown of key components.
        3. **Real-world Applications**: Two concrete, practical uses.
        4. **Interview Questions / Deep Dives**: Two interesting concepts or questions to test understanding.
        
        Format strictly in Markdown with beautiful headers, subheaders, and bullet points. Use code blocks if the concept is technical."""
        return EduGenieAI._generate(prompt, temperature=temperature, model_name=model_name)

    @staticmethod
    def generate_quiz(topic: str, difficulty: str = "Medium", quiz_type: str = "MCQs", temperature: float = 0.8, model_name: str = DEFAULT_MODEL) -> str:
        prompt = f"""Generate a 5-question quiz on '{topic}' at a '{difficulty}' difficulty level. 
        Quiz Type: {quiz_type}.
        
        Format requirements:
        Return ONLY a JSON array of objects representing the quiz questions, with the structure:
        [
          {{
            "id": 1,
            "question": "Question text here?",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A",
            "explanation": "Brief explanation of why Option A is correct."
          }}
        ]
        
        If the quiz type is 'True/False', 'options' should be ["True", "False"].
        If the quiz type is 'Fill in the blanks', 'options' should contain the correct term and 3 distractor terms.
        
        Do not add any markdown formatting (like ```json), just output the raw JSON text."""
        
        raw_res = EduGenieAI._generate(prompt, temperature=temperature, max_tokens=1500, model_name=model_name)
        # Clean up in case Gemini returns markdown block
        cleaned = raw_res.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.replace("```json", "").replace("```", "").strip()
        
        try:
            # Validate JSON
            json.loads(cleaned)
            return cleaned
        except Exception:
            # Return a valid mock JSON if parsing fails
            return json.dumps(EduGenieAI._get_mock_quiz(topic, difficulty, quiz_type))

    @staticmethod
    def generate_roadmap(topic: str, temperature: float = 0.7, model_name: str = DEFAULT_MODEL) -> str:
        prompt = f"""Create a highly structured monthly learning roadmap for mastering '{topic}'.
        
        Please format strictly as JSON so we can render it dynamically on the frontend. The response must be a single JSON object with the format:
        {{
          "topic": "{topic}",
          "milestones": [
            {{
              "week": 1,
              "title": "Introduction & Fundamentals",
              "topics": ["Topic A", "Topic B", "Topic C"],
              "resources": ["Resource Title (Website/Book/Video)", "Another resource name"],
              "projects": ["A small, practical starter project"]
            }}
          ],
          "additional_tips": "A couple of sentences of general learning advice."
        }}
        
        Provide 4 milestones (Weeks 1 to 4). Return ONLY raw JSON text. No markdown wraps."""
        
        raw_res = EduGenieAI._generate(prompt, temperature=temperature, max_tokens=3000, model_name=model_name)
        cleaned = raw_res.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.replace("```json", "").replace("```", "").strip()
            
        try:
            json.loads(cleaned)
            return cleaned
        except Exception:
            return json.dumps(EduGenieAI._get_mock_roadmap(topic))

    @staticmethod
    def summarize(text: str, summary_type: str = "Detailed Summary", temperature: float = 0.6, model_name: str = DEFAULT_MODEL) -> str:
        prompt = f"""Summarize the following text.
        Summary Type: {summary_type}
        
        Text to summarize:
        ---
        {text}
        ---
        
        Provide a concise overview, followed by:
        - Core takeaways (bullet points)
        - Highlighted key definitions / formulas / concepts
        - 3 key index terms (keywords)
        
        Format beautifully in Markdown."""
        return EduGenieAI._generate(prompt, temperature=temperature, model_name=model_name)

    @staticmethod
    def solve_homework(problem_text: str, context_details: str = None, temperature: float = 0.7, model_name: str = DEFAULT_MODEL) -> str:
        prompt = f"""Solve this academic homework question/problem.
        
        Problem Details:
        {problem_text}
        
        Context/Constraints:
        {context_details if context_details else "None"}
        
        Provide a complete step-by-step breakdown:
        1. **Given Information / Key Variables**
        2. **Theoretical Concepts / Formulas Applied**
        3. **Step-by-Step Calculation / Derivation**
        4. **Final Structured Solution**
        
        Explain every transition logically. Format beautifully in Markdown."""
        return EduGenieAI._generate(prompt, temperature=temperature, model_name=model_name)

    @staticmethod
    def generate_flashcards(topic: str, difficulty: str = "Medium", temperature: float = 0.7, model_name: str = DEFAULT_MODEL) -> str:
        prompt = f"""Generate a list of 5 study flashcards for the topic '{topic}' (Difficulty: {difficulty}).
        
        Format requirements:
        Return ONLY a JSON array of objects, with each object containing:
        [
          {{
            "front": "Question/Term",
            "back": "Answer/Explanation"
          }}
        ]
        
        Return ONLY the raw JSON string."""
        raw_res = EduGenieAI._generate(prompt, temperature=temperature, max_tokens=1500, model_name=model_name)
        cleaned = raw_res.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.replace("```json", "").replace("```", "").strip()
            
        try:
            json.loads(cleaned)
            return cleaned
        except Exception:
            return json.dumps([
                {"front": f"What is the primary goal of {topic}?", "back": f"The primary goal is to solve relevant problems and manage systems in the domain of {topic} efficiently."},
                {"front": f"Name a key concept in {topic}.", "back": "A key concept is optimizing core workflows, analyzing inputs, and modeling outputs based on field principles."},
                {"front": f"How does one get started with {topic}?", "back": "By studying the foundational syntax, learning core constraints, and working on practical, tiny projects."},
                {"front": f"What is a common pitfall in {topic}?", "back": "Ignoring standard formatting and neglecting to set clear boundaries or scopes for tasks."},
                {"front": f"Where is {topic} widely applied today?", "back": "In modern software systems, academic research labs, and next-generation automated workflows."}
            ])

    @staticmethod
    def _get_mock_response(prompt: str) -> str:
        # Generate logical markdown text for fallback
        lowered = prompt.lower()
        if "sql" in lowered:
            return """# SQL (Structured Query Language)
SQL is the standard language used to communicate with databases.

## 1. Definition
SQL stands for **Structured Query Language**. It is a domain-specific language used in programming and designed for managing data held in a relational database management system (RDBMS).

## 2. Analogies
Think of SQL as a **supermarket concierge**. You give the concierge a shopping list (your SQL query), and they search through the aisles (tables) to return the exact items (rows) you asked for.

## 3. Core Commands
- `SELECT`: Retrieves data from a database.
- `INSERT`: Adds new records.
- `UPDATE`: Modifies existing records.
- `DELETE`: Removes records.

## 4. Interview Practice Questions
1. *What is the difference between Inner Join and Left Join?*
   - Inner Join returns rows that have matching values in both tables. Left Join returns all rows from the left table and matched rows from the right.
2. *What is a primary key?*
   - A primary key uniquely identifies each record in a table. It cannot contain NULL values."""
        
        elif "blockchain" in lowered:
            return """# Blockchain Concept Breakdown
Here is an overview of Blockchain technology.

## 1. Analogy (Like I'm 10)
Imagine a **giant diary** that everyone in school has a copy of. Whenever someone swaps a card or shares a toy, everyone writes it down in their diary at the same time. If one sneaky student tries to change their diary to say they have more cards, the other students look at their own diaries and realize it's a lie. That's a blockchain!

## 2. Core Principles
- **Decentralization**: No single person owns the database.
- **Transparency**: Everyone can view transaction histories.
- **Immutability**: Once written, data cannot be erased or modified.

## 3. Applications
- Cryptocurrencies (Bitcoin, Ethereum).
- Supply Chain Tracking (ensuring products are authentic)."""
        
        return f"""# EduGenie Response (Demo Mode)
You asked: "{prompt[:60]}..."

Here is a structured educational response generated by the local engine:

## Core Details
- **Subject Analysis**: Foundational concept evaluation.
- **Key Takeaway**: Continuous practice, logical abstraction, and testing assumptions are critical to learning.
- **Recommendations**: Try using the Concept Explainer or Quiz Generator tabs in the sidebar to test your skills further.

*Note: For actual AI-driven generation, configure a valid `GEMINI_API_KEY` in your `.env` file.*"""

    @staticmethod
    def _get_mock_quiz(topic: str, difficulty: str, quiz_type: str) -> list:
        return [
            {
                "id": 1,
                "question": f"Which of the following is a primary foundational concept of {topic}?",
                "options": ["Abstraction", "Manual compilation", "Static storage", "Single threading"],
                "answer": "Abstraction",
                "explanation": "Abstraction is a core principle used to hide details and show only the essentials."
            },
            {
                "id": 2,
                "question": f"Is it true that {topic} is only applicable in large enterprise architectures?",
                "options": ["True", "False"],
                "answer": "False",
                "explanation": "No, it is highly scalable and can be applied to projects of any size, from simple scripts to global architectures."
            },
            {
                "id": 3,
                "question": f"Complete the blank: Proper testing of {topic} helps in preventing ___ errors.",
                "options": ["runtime", "formatting", "syntax", "compilation"],
                "answer": "runtime",
                "explanation": "Runtime errors are caught during execution, and comprehensive test suites help catch them early."
            },
            {
                "id": 4,
                "question": f"What difficulty level quiz is currently running?",
                "options": ["Easy", "Medium", "Hard", "All of the above"],
                "answer": difficulty,
                "explanation": f"The quiz was generated under the user-defined '{difficulty}' difficulty constraint."
            },
            {
                "id": 5,
                "question": f"What is the best way to master {topic}?",
                "options": ["Reading manuals", "Practical building", "Watching video tutorials", "All of the above"],
                "answer": "All of the above",
                "explanation": "A mix of theoretical reading, video learning, and most importantly, hands-on development leads to mastery."
            }
        ]

    @staticmethod
    def _get_mock_roadmap(topic: str) -> dict:
        return {
            "topic": topic,
            "milestones": [
                {
                    "week": 1,
                    "title": "Foundations & Syntax Setup",
                    "topics": ["Variables & Data Types", "Control Flows", "Installing Toolchains"],
                    "resources": ["Official Documentation", "EduGenie Introductory Video Guides"],
                    "projects": ["Build a simple CLI input analyzer"]
                },
                {
                    "week": 2,
                    "title": "Data Structures & Functions",
                    "topics": ["Lists, Maps, Sets", "Reusable Functions", "Scope Handling"],
                    "resources": ["W3Schools / MDN Web Docs", "Intermediate Tutorials on YouTube"],
                    "projects": ["Create a custom task tracker app"]
                },
                {
                    "week": 3,
                    "title": "APIs & Data Storage Integration",
                    "topics": ["REST APIs", "Connecting to SQL/NoSQL databases", "Parsing JSON payloads"],
                    "resources": ["Database manuals", "FastAPI/Express.js documents"],
                    "projects": ["Build an API backend with persistent storage"]
                },
                {
                    "week": 4,
                    "title": "Testing & Deployment Prep",
                    "topics": ["Unit testing strategies", "Writing assertions", "Docker configuration Basics"],
                    "resources": ["Docker Hub Guides", "Jest/PyTest Framework docs"],
                    "projects": ["Containerize your project and deploy locally"]
                }
            ],
            "additional_tips": "Consistency beats intensity. Set aside 30-45 minutes every day to code and solve micro-problems."
        }
