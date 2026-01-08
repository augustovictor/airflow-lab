from datetime import datetime, timedelta
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
import random

with DAG(
    "my-first-dag",
    default_args={
        "retries": 1,
    },
    description="My first dag",
    schedule=timedelta(days=1),
    start_date=datetime(2026, 1, 1),
    catchup=True,
    tags=["lab"],
) as dag:
    t1 = BashOperator(
        task_id="print_date",
        bash_command="date"
    )
    random_sleep = random.randint(1, 10)

    t2 = BashOperator(
        task_id="wait",
        depends_on_past=False,
        bash_command=f"sleep {random_sleep}",
        retries=3,
    )

    t3 = BashOperator(
        task_id="print_end",
        bash_command="echo Finished."
    )

    t1 >> t2 >> t3

