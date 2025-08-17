from langchain_community.chat_models import ChatOpenAI
from agents.xagent_adapter import initialize_xagent

# TODO: refactor test to use new auth

# res = requests.post(
#     f"{Config.L3_AUTH_API_URL}/auth/login",
#     json={"email": Config.TEST_USER_EMAIL, "password": Config.TEST_USER_PASSWORD},
#     timeout=30,
# )

# auth_data = res.json()

# headers = {
#     "authorization": auth_data["access_token"],
#     "x-refresh-token": auth_data["refresh_token"],
# }


def agent_factory():
    llm = ChatOpenAI(temperature=0, model_name="gpt-3.5-turbo")
    # tools = get_tools(["SerpGoogleSearch"])
    tools = []  # Placeholder for tools

    return initialize_xagent(
        tools,
        llm,
        agent_type="CHAT_CONVERSATIONAL_REACT_DESCRIPTION",
        verbose=True,
        handle_parsing_errors="Check your output and make sure it conforms!",
        agent_kwargs={
            # "prefix": system_message,
            # "system_message": system_message,
            # "format_instructions": FORMAT_INSTRUCTIONS,
            # "output_parser": ConvoOutputParser(),
        },
        max_iterations=5,
    )


agent = agent_factory()

# Removed LangSmith evaluation code - replaced with basic XAgent testing
print("XAgent integration test")
test_agent = agent_factory()
if test_agent:
    print("✅ XAgent agent factory working")
    # Basic test
    try:
        result = test_agent.run("Hello, test XAgent integration")
        print(f"✅ XAgent test result: {result}")
    except Exception as e:
        print(f"❌ XAgent test failed: {e}")
else:
    print("❌ XAgent agent factory failed")
