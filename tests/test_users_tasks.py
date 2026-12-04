from unittest.mock import MagicMock
from unittest.mock import patch

from celery.schedules import crontab

from config.celery_app import setup_periodic_tasks
from dkmovie.users.tasks import clear_expired_usersessions


def test_clear_expired_usersessions_calls_management_command():
    with patch("dkmovie.users.tasks.call_command") as mock_call_command:
        clear_expired_usersessions()

    mock_call_command.assert_called_once_with("clear_usersessions")


def test_setup_periodic_tasks_registers_clear_expired_usersessions():
    sender = MagicMock()

    setup_periodic_tasks(sender)

    sender.add_periodic_task.assert_any_call(
        crontab(minute=0, hour=3),
        clear_expired_usersessions.s(),
        name="Clear expired user sessions",
    )
