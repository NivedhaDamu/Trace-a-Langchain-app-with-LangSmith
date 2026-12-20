
from langchain_openai import ChatOpenAI

# Initialize the OpenAI model using LangChain
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# Three different prompts
prompts = [
    "What is Python? Explain in 3 simple sentences.",

    "Explain the difference between SQL and NoSQL databases with examples.",

    """You are a senior data engineering mentor.
    Explain the complete architecture of a modern data engineering pipeline.
    Include data ingestion, storage, transformation, orchestration,
    data quality, monitoring and reporting.
    Give practical examples of AWS services used at each stage.
    """
]

# Send each prompt to OpenAI and print the response
for i, prompt in enumerate(prompts, start=1):

    print("\n" + "=" * 60)
    print(f"RUN {i}")
    print("=" * 60)

    response = llm.invoke(prompt)

    print("PROMPT:")
    print(prompt)

    print("\nANSWER:")
    print(response.content)
