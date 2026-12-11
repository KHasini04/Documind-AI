from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict

LeadTimeOption = Literal["7_days", "3_days", "1_day", "same_day", "custom"]


class CreateReminderPayload(BaseModel):
    document_id: UUID
    extracted_item_id: UUID | None = None
    title: str
    due_date_utc: datetime
    lead_time_option: LeadTimeOption = "1_day"
    notification_time: str = "09:00"
    custom_time_utc: datetime | None = None
    timezone: str = "Asia/Kolkata"
    description: str | None = None
    action_required: str | None = None


class CreateBatchRemindersPayload(BaseModel):
    document_id: UUID
    extracted_item_id: UUID | None = None
    title: str
    due_date_utc: datetime
    lead_time_options: list[LeadTimeOption]
    notification_time: str = "09:00"
    custom_time_utc: datetime | None = None
    timezone: str = "Asia/Kolkata"
    description: str | None = None
    action_required: str | None = None


class UpdateReminderPayload(BaseModel):
    title: str | None = None
    due_date_utc: datetime | None = None
    reminder_time_utc: datetime | None = None
    lead_time_option: LeadTimeOption | None = None
    timezone: str | None = None
    delivery_status: str | None = None
    action_required: str | None = None


class ReminderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID
    document_id: UUID
    document_name: str | None = None
    extracted_item_id: UUID | None = None
    title: str
    description: str | None = None
    action_required: str | None = None
    due_date_utc: datetime
    reminder_time_utc: datetime
    lead_time_option: str
    timezone: str
    delivery_status: str
    attempt_count: int
    sent_at: datetime | None = None
    next_retry_at: datetime | None = None
    failure_reason: str | None = None
    created_at: datetime


class ReminderListResponse(BaseModel):
    items: list[ReminderResponse]
    total: int


class BatchReminderResponse(BaseModel):
    created: list[ReminderResponse]
    skipped: list[str]
    total_created: int
