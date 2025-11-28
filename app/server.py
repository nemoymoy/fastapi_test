from fastapi import FastAPI
from schema import CreateTodoRequest, SearchTodoResponse, UpdateTodoResponse, DeleteTodoResponse, UpdateTodoRequest, \
    CreateTodoResponse, GetTodoResponse
from lifespan import lifespan
from dependency import SessionDependency
from sqlalchemy import select
from constatnts import SUCCESS_RESPONSE
import models
import crud
import datetime


app = FastAPI(
    title="Todo API",
    lifespan=lifespan
)

@app.post('/api/v1/todo', response_model=CreateTodoResponse)
async def create_todo(todo: CreateTodoRequest, session: SessionDependency):
    todo_dict = todo.model_dump(exclude_unset=True)
    todo_orm_obj = models.Todo(**todo_dict)
    await crud.add_item(session, todo_orm_obj)
    return todo_orm_obj.id_dict

@app.get('/api/v1/todo/{todo_id}', response_model=GetTodoResponse)
async def get_todo(todo_id: int, session: SessionDependency):
    todo_orm_obj = await crud.get_item_by_id(session, models.Todo, todo_id)
    return todo_orm_obj.dict

@app.get('/api/v1/todo', response_model=SearchTodoResponse)
async def search_todo(session: SessionDependency, title: str, important: bool | None = False):
    query = select(models.Todo).where(models.Todo.title == title, models.Todo.important == important).limit(10000)
    todos = await session.scalars(query)
    return {'results': [todo.dict for todo in todos]}

@app.patch('/api/v1/todo/{todo_id}', response_model=UpdateTodoResponse)
async def update_todo(todo_id: int, todo_data: UpdateTodoRequest, session: SessionDependency):
    todo_dict = todo_data.model_dump(exclude_unset=True)
    if todo_dict.get('done'):
        todo_dict['end_time'] = datetime.datetime.now()
    todo_orm_obj = await crud.get_item_by_id(session, models.Todo, todo_id)
    for field, value in todo_dict.items():
        setattr(todo_orm_obj, field, value)
    await crud.add_item(session, todo_orm_obj)
    return SUCCESS_RESPONSE

@app.delete('/api/v1/todo/{todo_id}', response_model=DeleteTodoResponse)
async def delete_todo(todo_id: int, session: SessionDependency):
    todo_orm_obj = await crud.get_item_by_id(session, models.Todo, todo_id)
    await crud.delete_item(session, todo_orm_obj)
    return SUCCESS_RESPONSE