Task 2: Master Prompt Templates - The Foundation
Template Transformation Pipeline
Template
"Tell me about {topic}"
Raw template with variables
+
Variables
topic="LangChain"
Input data
=
Result
"Tell me about LangChain"
Ready for LLM
Basic Prompt Templates - Start Here!
💡 Concept:
Basic templates are the simplest form - a string with placeholders like {variable} that get replaced with actual values.
📝 Create basic_template.py
from langchain_core.prompts import PromptTemplate

# 1. Create a basic template
template = PromptTemplate(
    input_variables=["product", "feature"],
    template="Generate a marketing slogan for {product} highlighting {feature}."
)

# 2. Use the template
prompt = template.format(product="LangChain", feature="AI orchestration")
print("Generated prompt:", prompt)

# 3. Try different variables
examples = [
    {"product": "Smartphone", "feature": "camera quality"},
    {"product": "Electric Car", "feature": "eco-friendly"},
    {"product": "AI Assistant", "feature": "natural conversation"}
]

for example in examples:
    result = template.format(**example)
    print(f"• {result}")

# Save progress
with open('/root/basic-templates.txt', 'w') as f:
    f.write("BASIC_TEMPLATES_COMPLETE")
Copy
✅ Execute: cd /root/langchain-lab && python basic_template.py
Chat Templates - Conversation Flow
💡 Concept:
Chat templates structure conversations with different message types: system (instructions), human (user), and assistant (AI) messages.
🎭 Message Flow Animation:
SYSTEM: You are a {role} expert.
HUMAN: Explain {concept} to me.
ASSISTANT: I'll explain {concept} as a {role} expert.
📝 Create chat_template.py
from langchain_core.prompts import ChatPromptTemplate

# Create a chat template
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {role} expert with {years} years of experience."),
    ("human", "Explain {concept} to me in simple terms."),
    ("assistant", "I'll explain {concept} step by step.")
])

# Generate messages
messages = chat_template.format_messages(
    role="Python programming",
    years="10",
    concept="decorators"
)

print("🎭 Generated Chat Conversation:")
for msg in messages:
    role_color = {"system": "🔵", "human": "🟢", "assistant": "🟣"}
    icon = role_color.get(msg.type, "⚪")
    print(f"{icon} {msg.type.upper()}: {msg.content}")

# Try different scenarios
scenarios = [
    {"role": "Data Science", "years": "5", "concept": "machine learning"},
    {"role": "Web Development", "years": "8", "concept": "REST APIs"},
]

for scenario in scenarios:
    print(f"\n📋 Scenario: {scenario['concept']}")
    messages = chat_template.format_messages(**scenario)
    print(f"   System: {messages[0].content}")

with open('/root/chat-templates.txt', 'w') as f:
    f.write("CHAT_TEMPLATES_COMPLETE")
Copy
✅ Execute: cd /root/langchain-lab && python chat_template.py
Few-Shot Templates - Learn by Example
💡 Concept:
Few-shot templates teach the AI by showing examples. The AI learns the pattern from examples and applies it to new inputs.
🧠 Pattern Learning Process:
Example 1: happy → sad ✓
Example 2: tall → short ✓
New Input: hot → ???
AI Prediction: hot → cold 🎯
📝 Create few_shot_template.py
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate

# Define examples that teach the pattern
examples = [
    {"input": "happy", "output": "sad"},
    {"input": "tall", "output": "short"},
    {"input": "fast", "output": "slow"},
    {"input": "hot", "output": "cold"}
]

# Template for each example
example_template = PromptTemplate(
    input_variables=["input", "output"],
    template="Input: {input}\nOutput: {output}"
)

# Few-shot template
few_shot_template = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_template,
    prefix="Find the opposite of each word:",
    suffix="Input: {word}\nOutput:",
    input_variables=["word"]
)

# Test the pattern learning
test_words = ["big", "light", "expensive", "difficult"]

print("🎯 Few-Shot Learning in Action:")
print("=" * 40)

for word in test_words:
    prompt = few_shot_template.format(word=word)
    print(f"\n📝 Generated Prompt for '{word}':")
    print(prompt)
    print("-" * 30)

# Advanced: Dynamic example selection
print("\n🔄 Advanced: Selective Examples")
selected_examples = examples[:2]  # Use only first 2 examples
dynamic_template = FewShotPromptTemplate(
    examples=selected_examples,
    example_prompt=example_template,
    prefix="Learn the pattern from these examples:",
    suffix="Input: {word}\nOutput:",
    input_variables=["word"]
)

prompt = dynamic_template.format(word="bright")
print(prompt)

with open('/root/few-shot-templates.txt', 'w') as f:
    f.write("FEW_SHOT_TEMPLATES_COMPLETE")
Copy
✅ Execute: cd /root/langchain-lab && python few_shot_template.py
Advanced Templates - Production Ready
💡 Concept:
Advanced features include validation, partial variables, output parsers, and conditional logic for production applications.
Template Validation Process:
INPUT
Template + Variables
→
VALIDATE
Check Rules
→
OUTPUT
Safe Prompt
📝 Create advanced_templates.py
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

# 1. Template with Validation
def validate_topic_length(topic):
    if len(topic) > 50:
        raise ValueError("Topic too long!")
    return True

safe_template = PromptTemplate(
    input_variables=["topic"],
    template="Write a summary about {topic}",
    validate_template=True
)

# 2. Partial Templates (Pre-filled variables)
partial_template = PromptTemplate(
    input_variables=["task"],
    template="As an expert {role}, please help with: {task}",
    partial_variables={"role": "AI consultant"}
)

# 3. Structured Output with Pydantic
class ProductReview(BaseModel):
    rating: int = Field(description="Rating from 1-5")
    pros: list[str] = Field(description="List of advantages")
    cons: list[str] = Field(description="List of disadvantages")
    recommendation: str = Field(description="Final recommendation")

parser = PydanticOutputParser(pydantic_object=ProductReview)

structured_template = PromptTemplate(
    template="Review this product: {product}\n{format_instructions}",
    input_variables=["product"],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)

# 4. Conditional Templates
def create_conditional_template(user_level):
    if user_level == "beginner":
        template = "Explain {concept} in very simple terms with examples."
    elif user_level == "intermediate":
        template = "Explain {concept} with some technical details."
    else:  # advanced
        template = "Provide a comprehensive technical explanation of {concept}."

    return PromptTemplate(
        input_variables=["concept"],
        template=template
    )

# Test all features
print("⚡ Advanced Template Features Demo")
print("=" * 45)

# Test partial template
print("\n1️⃣ Partial Template:")
prompt1 = partial_template.format(task="optimize database queries")
print(f"   {prompt1}")

# Test structured output
print("\n2️⃣ Structured Output Template:")
prompt2 = structured_template.format(product="iPhone 15")
print(f"   {prompt2[:100]}...")

# Test conditional templates
print("\n3️⃣ Conditional Templates:")
for level in ["beginner", "intermediate", "advanced"]:
    template = create_conditional_template(level)
    prompt = template.format(concept="machine learning")
    print(f"   {level.upper()}: {prompt}")

# Best Practices Summary
print("\n🎯 Template Best Practices:")
best_practices = [
    "Always validate user inputs",
    "Use partial variables for constants",
    "Structure outputs with Pydantic",
    "Make templates conditional when needed",
    "Keep templates readable and maintainable"
]

for i, practice in enumerate(best_practices, 1):
    print(f"   {i}. {practice}")

with open('/root/advanced-templates.txt', 'w') as f:
    f.write("ADVANCED_TEMPLATES_COMPLETE")
Copy
✅ Execute: cd /root/langchain-lab && python advanced_templates.py

