from airflow.decorators import dag, task

@dag(
    dag_id="versioning_dag",
)
def versioned_dag():
    @task.python
    def first_task():
        print("This is the  first task")

    @task.python
    def second_task():
        print("This is the  second task")

    @task.python
    def third_task():
        print("This is the  third task")
        
    @task.python
    def fourth_task():
        print("This is the vdersioned task")
    first=first_task()
    second=second_task() 
    third=third_task()
    fourth=fourth_task()

    first >> second >>third >> fourth

#Instantiating the dag
versioned_dag()
   
   

     

