from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Teams(BaseModel):
    name: Optional[str]=None
    owner_id: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTeams(BaseModel):
    name: Optional[str]=None
    owner_id: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TeamMembers(BaseModel):
    user_id: int
    team_id: int
    role: Optional[str]=None
    joined_at: Optional[Any]=None


class ReadTeamMembers(BaseModel):
    user_id: int
    team_id: int
    role: Optional[str]=None
    joined_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    team_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    target_completion_date: Optional[datetime.date]=None
    workflow_json: Optional[str]=None
    created_at: Optional[Any]=None


class ReadProjects(BaseModel):
    team_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    target_completion_date: Optional[datetime.date]=None
    workflow_json: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    assignee_id: Optional[int]=None
    due_date: Optional[Any]=None
    parent_task_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    project_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    assignee_id: Optional[int]=None
    due_date: Optional[Any]=None
    parent_task_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None


class ReadComments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Attachments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_size_bytes: Optional[int]=None
    created_at: Optional[Any]=None


class ReadAttachments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_size_bytes: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskDependencies(BaseModel):
    blocking_task_id: int
    dependent_task_id: int
    type: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTaskDependencies(BaseModel):
    blocking_task_id: int
    dependent_task_id: int
    type: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: Optional[int]=None
    related_task_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    created_at: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: Optional[int]=None
    related_task_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTeamMembers(BaseModel):
    user_id: int = Field(...)
    team_id: int = Field(...)
    role: Optional[str]=None
    joined_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttachments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_size_bytes: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    team_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    target_completion_date: Optional[Any]=None
    workflow_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    project_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    assignee_id: Optional[int]=None
    due_date: Optional[str]=None
    parent_task_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTeams(BaseModel):
    name: Optional[str]=None
    owner_id: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeamMembersUserId(BaseModel):
    user_id: int = Field(...)
    team_id: int = Field(...)
    role: Optional[str]=None
    joined_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskDependencies(BaseModel):
    blocking_task_id: int = Field(...)
    dependent_task_id: int = Field(...)
    type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttachmentsId(BaseModel):
    id: int = Field(...)
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    file_name: Optional[str]=None
    file_path: Optional[str]=None
    file_size_bytes: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    team_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    target_completion_date: Optional[Any]=None
    workflow_json: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    assignee_id: Optional[int]=None
    due_date: Optional[str]=None
    parent_task_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeamsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    owner_id: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskDependenciesBlockingTaskId(BaseModel):
    blocking_task_id: int = Field(...)
    dependent_task_id: int = Field(...)
    type: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: int = Field(...)
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Optional[int]=None
    related_task_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    related_task_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTeamMembersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_team_members_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetAttachmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_attachments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTeamsIdQueryParams(BaseModel):
    """Query parameter validation for get_teams_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskDependenciesBlockingTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_dependencies_blocking_task_id"""
    blocking_task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTeamMembersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_team_members_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttachmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attachments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTeamsIdQueryParams(BaseModel):
    """Query parameter validation for delete_teams_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskDependenciesBlockingTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_dependencies_blocking_task_id"""
    blocking_task_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
