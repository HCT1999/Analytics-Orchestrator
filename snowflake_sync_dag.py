from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.dummy_operator import DummyOperator
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator

default_args = {
    'owner': 'data_engineering_team',
    'depends_on_past': False,
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'enterprise_snowflake_sync_v2',
    default_args=default_args,
    description='Syncs transactional data to Snowflake analytics layers',
    schedule_interval=timedelta(days=1),
    start_date=datetime(2025, 1, 1),
    catchup=False,
) as dag:

    start_task = DummyOperator(task_id='start')

    # Mock Snowflake Operator execution for dimensional data
    sync_dimensions = SnowflakeOperator(
        task_id='sync_customer_dimensions',
        snowflake_conn_id='snowflake_default',
        sql='CALL SP_SYNC_DIMENSIONS();'
    )

    end_task = DummyOperator(task_id='end')

    start_task >> sync_dimensions >> end_task
