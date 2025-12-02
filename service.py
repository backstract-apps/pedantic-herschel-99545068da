from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_team_members(db: Session):

    query = db.query(models.TeamMembers)

    team_members_all = query.all()
    team_members_all = (
        [new_data.to_dict() for new_data in team_members_all]
        if team_members_all
        else team_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_members_all": team_members_all},
    }
    return res


async def get_attachments(db: Session):

    query = db.query(models.Attachments)

    attachments_all = query.all()
    attachments_all = (
        [new_data.to_dict() for new_data in attachments_all]
        if attachments_all
        else attachments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_all": attachments_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_comments(db: Session):

    query = db.query(models.Comments)

    comments_all = query.all()
    comments_all = (
        [new_data.to_dict() for new_data in comments_all]
        if comments_all
        else comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_all": comments_all},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_task_dependencies(db: Session):

    query = db.query(models.TaskDependencies)

    task_dependencies_all = query.all()
    task_dependencies_all = (
        [new_data.to_dict() for new_data in task_dependencies_all]
        if task_dependencies_all
        else task_dependencies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_dependencies_all": task_dependencies_all},
    }
    return res


async def get_teams(db: Session):

    query = db.query(models.Teams)

    teams_all = query.all()
    teams_all = (
        [new_data.to_dict() for new_data in teams_all] if teams_all else teams_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_all": teams_all},
    }
    return res


async def get_team_members_user_id(db: Session, user_id: int):

    query = db.query(models.TeamMembers)
    query = query.filter(and_(models.TeamMembers.user_id == user_id))

    team_members_one = query.first()

    team_members_one = (
        (
            team_members_one.to_dict()
            if hasattr(team_members_one, "to_dict")
            else vars(team_members_one)
        )
        if team_members_one
        else team_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_members_one": team_members_one},
    }
    return res


async def get_attachments_id(db: Session, id: int):

    query = db.query(models.Attachments)
    query = query.filter(and_(models.Attachments.id == id))

    attachments_one = query.first()

    attachments_one = (
        (
            attachments_one.to_dict()
            if hasattr(attachments_one, "to_dict")
            else vars(attachments_one)
        )
        if attachments_one
        else attachments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_one": attachments_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def get_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    comments_one = query.first()

    comments_one = (
        (
            comments_one.to_dict()
            if hasattr(comments_one, "to_dict")
            else vars(comments_one)
        )
        if comments_one
        else comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_one": comments_one},
    }
    return res


async def get_teams_id(db: Session, id: int):

    query = db.query(models.Teams)
    query = query.filter(and_(models.Teams.id == id))

    teams_one = query.first()

    teams_one = (
        (teams_one.to_dict() if hasattr(teams_one, "to_dict") else vars(teams_one))
        if teams_one
        else teams_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_one": teams_one},
    }
    return res


async def get_task_dependencies_blocking_task_id(db: Session, blocking_task_id: int):

    query = db.query(models.TaskDependencies)
    query = query.filter(
        and_(models.TaskDependencies.blocking_task_id == blocking_task_id)
    )

    task_dependencies_one = query.first()

    task_dependencies_one = (
        (
            task_dependencies_one.to_dict()
            if hasattr(task_dependencies_one, "to_dict")
            else vars(task_dependencies_one)
        )
        if task_dependencies_one
        else task_dependencies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_dependencies_one": task_dependencies_one},
    }
    return res


async def post_team_members(db: Session, raw_data: schemas.PostTeamMembers):
    user_id: int = raw_data.user_id
    team_id: int = raw_data.team_id
    role: str = raw_data.role
    joined_at: str = convert_to_datetime(raw_data.joined_at)

    record_to_be_added = {
        "role": role,
        "team_id": team_id,
        "user_id": user_id,
        "joined_at": joined_at,
    }
    new_team_members = models.TeamMembers(**record_to_be_added)
    db.add(new_team_members)
    db.commit()
    db.refresh(new_team_members)
    team_members_inserted_record = new_team_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_members_inserted_record": team_members_inserted_record},
    }
    return res


async def post_attachments(db: Session, raw_data: schemas.PostAttachments):
    task_id: int = raw_data.task_id
    user_id: int = raw_data.user_id
    file_name: str = raw_data.file_name
    file_path: str = raw_data.file_path
    file_size_bytes: int = raw_data.file_size_bytes
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "task_id": task_id,
        "user_id": user_id,
        "file_name": file_name,
        "file_path": file_path,
        "created_at": created_at,
        "file_size_bytes": file_size_bytes,
    }
    new_attachments = models.Attachments(**record_to_be_added)
    db.add(new_attachments)
    db.commit()
    db.refresh(new_attachments)
    attachments_inserted_record = new_attachments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_inserted_record": attachments_inserted_record},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    team_id: int = raw_data.team_id
    name: str = raw_data.name
    status: str = raw_data.status
    target_completion_date: datetime.date = convert_to_datetime(
        raw_data.target_completion_date
    )
    workflow_json: str = raw_data.workflow_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "status": status,
        "team_id": team_id,
        "created_at": created_at,
        "workflow_json": workflow_json,
        "target_completion_date": target_completion_date,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    project_id: int = raw_data.project_id
    title: str = raw_data.title
    status: str = raw_data.status
    priority: str = raw_data.priority
    assignee_id: int = raw_data.assignee_id
    due_date: str = convert_to_datetime(raw_data.due_date)
    parent_task_id: int = raw_data.parent_task_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "due_date": due_date,
        "priority": priority,
        "created_at": created_at,
        "project_id": project_id,
        "assignee_id": assignee_id,
        "parent_task_id": parent_task_id,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "is_active": is_active,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_teams(db: Session, raw_data: schemas.PostTeams):
    name: str = raw_data.name
    owner_id: int = raw_data.owner_id
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "owner_id": owner_id,
        "created_at": created_at,
        "description": description,
    }
    new_teams = models.Teams(**record_to_be_added)
    db.add(new_teams)
    db.commit()
    db.refresh(new_teams)
    teams_inserted_record = new_teams.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_inserted_record": teams_inserted_record},
    }
    return res


async def get_notifications(db: Session):

    query = db.query(models.Notifications)

    notifications_all = query.all()
    notifications_all = (
        [new_data.to_dict() for new_data in notifications_all]
        if notifications_all
        else notifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_all": notifications_all},
    }
    return res


async def post_comments(db: Session, raw_data: schemas.PostComments):
    task_id: int = raw_data.task_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "content": content,
        "task_id": task_id,
        "user_id": user_id,
        "created_at": created_at,
    }
    new_comments = models.Comments(**record_to_be_added)
    db.add(new_comments)
    db.commit()
    db.refresh(new_comments)
    comments_inserted_record = new_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_inserted_record": comments_inserted_record},
    }
    return res


async def put_team_members_user_id(db: Session, raw_data: schemas.PutTeamMembersUserId):
    user_id: int = raw_data.user_id
    team_id: int = raw_data.team_id
    role: str = raw_data.role
    joined_at: str = convert_to_datetime(raw_data.joined_at)

    query = db.query(models.TeamMembers)
    query = query.filter(and_(models.TeamMembers.user_id == user_id))
    team_members_edited_record = query.first()

    if team_members_edited_record:
        for key, value in {
            "role": role,
            "team_id": team_id,
            "user_id": user_id,
            "joined_at": joined_at,
        }.items():
            setattr(team_members_edited_record, key, value)

        db.commit()
        db.refresh(team_members_edited_record)

        team_members_edited_record = (
            team_members_edited_record.to_dict()
            if hasattr(team_members_edited_record, "to_dict")
            else vars(team_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_members_edited_record": team_members_edited_record},
    }
    return res


async def post_task_dependencies(db: Session, raw_data: schemas.PostTaskDependencies):
    blocking_task_id: int = raw_data.blocking_task_id
    dependent_task_id: int = raw_data.dependent_task_id
    type: str = raw_data.type
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "type": type,
        "created_at": created_at,
        "blocking_task_id": blocking_task_id,
        "dependent_task_id": dependent_task_id,
    }
    new_task_dependencies = models.TaskDependencies(**record_to_be_added)
    db.add(new_task_dependencies)
    db.commit()
    db.refresh(new_task_dependencies)
    task_dependencies_inserted_record = new_task_dependencies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "task_dependencies_inserted_record": task_dependencies_inserted_record
        },
    }
    return res


async def put_attachments_id(db: Session, raw_data: schemas.PutAttachmentsId):
    id: int = raw_data.id
    task_id: int = raw_data.task_id
    user_id: int = raw_data.user_id
    file_name: str = raw_data.file_name
    file_path: str = raw_data.file_path
    file_size_bytes: int = raw_data.file_size_bytes
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Attachments)
    query = query.filter(and_(models.Attachments.id == id))
    attachments_edited_record = query.first()

    if attachments_edited_record:
        for key, value in {
            "id": id,
            "task_id": task_id,
            "user_id": user_id,
            "file_name": file_name,
            "file_path": file_path,
            "created_at": created_at,
            "file_size_bytes": file_size_bytes,
        }.items():
            setattr(attachments_edited_record, key, value)

        db.commit()
        db.refresh(attachments_edited_record)

        attachments_edited_record = (
            attachments_edited_record.to_dict()
            if hasattr(attachments_edited_record, "to_dict")
            else vars(attachments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_edited_record": attachments_edited_record},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    team_id: int = raw_data.team_id
    name: str = raw_data.name
    status: str = raw_data.status
    target_completion_date: datetime.date = convert_to_datetime(
        raw_data.target_completion_date
    )
    workflow_json: str = raw_data.workflow_json
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "team_id": team_id,
            "created_at": created_at,
            "workflow_json": workflow_json,
            "target_completion_date": target_completion_date,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "is_active": is_active,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    title: str = raw_data.title
    status: str = raw_data.status
    priority: str = raw_data.priority
    assignee_id: int = raw_data.assignee_id
    due_date: str = convert_to_datetime(raw_data.due_date)
    parent_task_id: int = raw_data.parent_task_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "due_date": due_date,
            "priority": priority,
            "created_at": created_at,
            "project_id": project_id,
            "assignee_id": assignee_id,
            "parent_task_id": parent_task_id,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def put_teams_id(db: Session, raw_data: schemas.PutTeamsId):
    id: int = raw_data.id
    name: str = raw_data.name
    owner_id: int = raw_data.owner_id
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Teams)
    query = query.filter(and_(models.Teams.id == id))
    teams_edited_record = query.first()

    if teams_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "owner_id": owner_id,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(teams_edited_record, key, value)

        db.commit()
        db.refresh(teams_edited_record)

        teams_edited_record = (
            teams_edited_record.to_dict()
            if hasattr(teams_edited_record, "to_dict")
            else vars(teams_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_edited_record": teams_edited_record},
    }
    return res


async def get_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    notifications_one = query.first()

    notifications_one = (
        (
            notifications_one.to_dict()
            if hasattr(notifications_one, "to_dict")
            else vars(notifications_one)
        )
        if notifications_one
        else notifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_one": notifications_one},
    }
    return res


async def delete_team_members_user_id(db: Session, user_id: int):

    query = db.query(models.TeamMembers)
    query = query.filter(and_(models.TeamMembers.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        team_members_deleted = record_to_delete.to_dict()
    else:
        team_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"team_members_deleted": team_members_deleted},
    }
    return res


async def put_task_dependencies_blocking_task_id(
    db: Session, raw_data: schemas.PutTaskDependenciesBlockingTaskId
):
    blocking_task_id: int = raw_data.blocking_task_id
    dependent_task_id: int = raw_data.dependent_task_id
    type: str = raw_data.type
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.TaskDependencies)
    query = query.filter(
        and_(models.TaskDependencies.blocking_task_id == blocking_task_id)
    )
    task_dependencies_edited_record = query.first()

    if task_dependencies_edited_record:
        for key, value in {
            "type": type,
            "created_at": created_at,
            "blocking_task_id": blocking_task_id,
            "dependent_task_id": dependent_task_id,
        }.items():
            setattr(task_dependencies_edited_record, key, value)

        db.commit()
        db.refresh(task_dependencies_edited_record)

        task_dependencies_edited_record = (
            task_dependencies_edited_record.to_dict()
            if hasattr(task_dependencies_edited_record, "to_dict")
            else vars(task_dependencies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_dependencies_edited_record": task_dependencies_edited_record},
    }
    return res


async def put_comments_id(db: Session, raw_data: schemas.PutCommentsId):
    id: int = raw_data.id
    task_id: int = raw_data.task_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))
    comments_edited_record = query.first()

    if comments_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "task_id": task_id,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(comments_edited_record, key, value)

        db.commit()
        db.refresh(comments_edited_record)

        comments_edited_record = (
            comments_edited_record.to_dict()
            if hasattr(comments_edited_record, "to_dict")
            else vars(comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_edited_record": comments_edited_record},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def delete_attachments_id(db: Session, id: int):

    query = db.query(models.Attachments)
    query = query.filter(and_(models.Attachments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attachments_deleted = record_to_delete.to_dict()
    else:
        attachments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_deleted": attachments_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def delete_teams_id(db: Session, id: int):

    query = db.query(models.Teams)
    query = query.filter(and_(models.Teams.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        teams_deleted = record_to_delete.to_dict()
    else:
        teams_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teams_deleted": teams_deleted},
    }
    return res


async def post_notifications(db: Session, raw_data: schemas.PostNotifications):
    user_id: int = raw_data.user_id
    related_task_id: int = raw_data.related_task_id
    type: str = raw_data.type
    message: str = raw_data.message
    is_read: int = raw_data.is_read
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "type": type,
        "is_read": is_read,
        "message": message,
        "user_id": user_id,
        "created_at": created_at,
        "related_task_id": related_task_id,
    }
    new_notifications = models.Notifications(**record_to_be_added)
    db.add(new_notifications)
    db.commit()
    db.refresh(new_notifications)
    notifications_inserted_record = new_notifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_inserted_record": notifications_inserted_record},
    }
    return res


async def delete_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        comments_deleted = record_to_delete.to_dict()
    else:
        comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_deleted": comments_deleted},
    }
    return res


async def delete_task_dependencies_blocking_task_id(db: Session, blocking_task_id: int):

    query = db.query(models.TaskDependencies)
    query = query.filter(
        and_(models.TaskDependencies.blocking_task_id == blocking_task_id)
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        task_dependencies_deleted = record_to_delete.to_dict()
    else:
        task_dependencies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_dependencies_deleted": task_dependencies_deleted},
    }
    return res


async def put_notifications_id(db: Session, raw_data: schemas.PutNotificationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    related_task_id: int = raw_data.related_task_id
    type: str = raw_data.type
    message: str = raw_data.message
    is_read: int = raw_data.is_read
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))
    notifications_edited_record = query.first()

    if notifications_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "is_read": is_read,
            "message": message,
            "user_id": user_id,
            "created_at": created_at,
            "related_task_id": related_task_id,
        }.items():
            setattr(notifications_edited_record, key, value)

        db.commit()
        db.refresh(notifications_edited_record)

        notifications_edited_record = (
            notifications_edited_record.to_dict()
            if hasattr(notifications_edited_record, "to_dict")
            else vars(notifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_edited_record": notifications_edited_record},
    }
    return res


async def delete_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notifications_deleted = record_to_delete.to_dict()
    else:
        notifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_deleted": notifications_deleted},
    }
    return res
