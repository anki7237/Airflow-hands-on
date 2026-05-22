from airflow.decorators import dag, task
from airflow.operators.bash import BashOperator
from datetime import datetime


@dag(
    dag_id="bash_dag",
    # start_date=datetime(2024, 1, 1),
    # schedule="@daily",
    # catchup=False
)
def bash_dag():
    @task.python
    def first_task():
        print("This is the  first task")

    @task.python
    def second_task():
        print("This is the  second task")

    @task.python
    def third_task():
        print("This is the  third task")

    @task.bash
    def bash_task_modern():
        return "echo https://airflow.apache.org/"

    bash_task_oldschool = BashOperator(
        task_id="bash_task_oldschool",
        bash_command="echo http://airflow.apache.org/"
    )    

    first=first_task()
    second=second_task() 
    third=third_task()
    modern=bash_task_modern()
    bash_task_oldschool=bash_task_oldschool

    first >> second >>third >> modern >>bash_task_oldschool

#Instantiating the dag
bash_dag()
   
   

     

