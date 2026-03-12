import pytest
from config.settings import Config

def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Environment to run tests against: dev, staging, prod"
    )

@pytest.fixture(scope="session")
def config(request):
    env = request.config.getoption("--env")
    return Config(env)

@pytest.fixture(scope="session", autouse=True)
def global_setup():
    print("\n🚀 Starting test session...")
    yield
    print("🏁 Test session finished.")