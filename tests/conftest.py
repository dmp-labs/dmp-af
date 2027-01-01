import freezegun
import pytest

# The kubernetes client builds its pydantic models on first access. freezegun reads every attribute of every
# loaded module after it replaces datetime, and pydantic cannot build a model that uses the replacement.
# Remove this when freezegun no longer triggers lazy module attributes.
freezegun.configure(extend_ignore_list=['kubernetes'])


def pytest_addoption(parser):
    parser.addoption('--run-airflow-tasks', action='store_true')
    parser.addoption('--allow-hosts=127.0.0.1,127.0.1.1')


@pytest.fixture(scope='session')
def run_airflow_tasks(pytestconfig):
    return pytestconfig.getoption('--run-airflow-tasks')
