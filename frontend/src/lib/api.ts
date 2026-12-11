import axios, { type InternalAxiosRequestConfig } from "axios";

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? "/api/v1",
  timeout: 10000,
  withCredentials: true,
});

export interface HealthResponse {
  status: "ok";
}

export interface AuthUser {
  id: string;
  email: string;
  full_name: string;
  is_verified: boolean;
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: "bearer";
  expires_in: number;
  user: AuthUser;
}

export interface RegistrationPayload {
  full_name: string;
  email: string;
  password: string;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export type ProcessingStatus =
  "uploaded" | "processing" | "completed" | "failed";

export interface DocumentRecord {
  id: string;
  original_filename: string;
  file_extension: "pdf" | "docx" | "txt";
  mime_type: string;
  file_size_bytes: number;
  processing_status: ProcessingStatus;
  processing_error: string | null;
  uploaded_at: string;
  processed_at: string | null;
  segment_count: number;
  page_count?: number | null;
}

export interface DocumentSegment {
  ordinal: number;
  text: string;
  source_kind: string;
  source_index: number;
  page_number: number | null;
}

export interface DocumentContent {
  id: string;
  processing_status: ProcessingStatus;
  processing_error: string | null;
  segments: DocumentSegment[];
}

export type ActivityEventType =
  | "document_uploaded"
  | "document_processing_completed"
  | "document_processing_failed"
  | "document_deleted";

export interface ActivityEvent {
  id: string;
  document_id: string;
  document_name: string;
  event_type: ActivityEventType;
  title: string;
  created_at: string;
}

export interface ActivityPage {
  items: ActivityEvent[];
  limit: number;
  offset: number;
  total: number;
}

let accessToken: string | null = null;
let refreshRequest: Promise<TokenResponse> | null = null;
let sessionRefreshed: ((result: TokenResponse) => void) | null = null;
let sessionExpired: (() => void) | null = null;

export function configureAuth(
  token: string | null,
  handlers?: {
    onRefresh?: (result: TokenResponse) => void;
    onExpire?: () => void;
  },
) {
  accessToken = token;
  if (handlers) {
    sessionRefreshed = handlers.onRefresh ?? null;
    sessionExpired = handlers.onExpire ?? null;
  }
}

api.interceptors.request.use((config: InternalAxiosRequestConfig) => {
  if (accessToken) config.headers.set("Authorization", `Bearer ${accessToken}`);
  return config;
});

export async function refreshSession(): Promise<TokenResponse> {
  if (!refreshRequest) {
    refreshRequest = api
      .post<TokenResponse>("/auth/refresh")
      .then(({ data }) => data)
      .finally(() => {
        refreshRequest = null;
      });
  }
  return refreshRequest;
}

api.interceptors.response.use(
  (response) => response,
  async (error: unknown) => {
    if (!axios.isAxiosError(error) || error.response?.status !== 401)
      throw error;
    const config = error.config as
      (InternalAxiosRequestConfig & { _authRetry?: boolean }) | undefined;
    if (!config || config._authRetry || config.url?.includes("/auth/")) {
      throw error;
    }
    config._authRetry = true;
    try {
      const refreshed = await refreshSession();
      configureAuth(refreshed.access_token);
      sessionRefreshed?.(refreshed);
      config.headers.set("Authorization", `Bearer ${refreshed.access_token}`);
      return await api.request(config);
    } catch (refreshError) {
      configureAuth(null);
      sessionExpired?.();
      throw refreshError;
    }
  },
);

export async function getApiHealth(): Promise<HealthResponse> {
  const response = await api.get<HealthResponse>("/health");
  return response.data;
}

export async function registerAccount(
  payload: RegistrationPayload,
): Promise<AuthUser> {
  const { data } = await api.post<AuthUser>("/auth/register", payload);
  return data;
}

export async function loginAccount(
  payload: LoginPayload,
): Promise<TokenResponse> {
  const { data } = await api.post<TokenResponse>("/auth/login", payload);
  return data;
}

export async function refreshAuthSession(): Promise<TokenResponse> {
  return refreshSession();
}

export async function logoutAccount(): Promise<void> {
  await api.post("/auth/logout");
}

export async function updateProfile(full_name: string): Promise<AuthUser> {
  const { data } = await api.patch<AuthUser>("/auth/me", { full_name });
  return data;
}

export async function listDocuments(): Promise<DocumentRecord[]> {
  const { data } = await api.get<DocumentRecord[]>("/documents");
  return data;
}

export async function uploadDocument(
  file: File,
  onProgress?: (percent: number) => void,
): Promise<DocumentRecord> {
  const form = new FormData();
  form.append("file", file);
  const { data } = await api.post<DocumentRecord>("/documents", form, {
    onUploadProgress: (event) => {
      if (event.total && onProgress) {
        onProgress(
          Math.min(100, Math.round((event.loaded / event.total) * 100)),
        );
      }
    },
  });
  return data;
}

export async function getDocumentContent(id: string): Promise<DocumentContent> {
  const { data } = await api.get<DocumentContent>(`/documents/${id}/content`);
  return data;
}

export async function deleteDocument(id: string): Promise<void> {
  await api.delete(`/documents/${id}`);
}

export async function listActivity(
  params: {
    limit?: number;
    offset?: number;
    search?: string;
  } = {},
): Promise<ActivityPage> {
  const { data } = await api.get<ActivityPage>("/activity", { params });
  return data;
}

export async function requestPasswordReset(
  email: string,
): Promise<{ message: string }> {
  const { data } = await api.post<{ message: string }>(
    "/auth/forgot-password",
    { email },
  );
  return data;
}

export async function resetPassword(
  token: string,
  password: string,
): Promise<void> {
  await api.post("/auth/reset-password", { token, password });
}

export interface ChatCitation {
  citation_id: number;
  document_id: string;
  chunk_id: string;
  page_number: number | null;
  source_kind: string;
  source_index: number;
  quote: string;
}

export interface ChatResponse {
  document_id: string;
  question: string;
  answer: string;
  citations: ChatCitation[];
  retrieval_method_used: string;
  insufficient_evidence: boolean;
  model_name: string;
}

export async function askDocumentQuestion(
  documentId: string,
  question: string,
  retrievalMethod?: "hybrid" | "bm25" | "dense",
): Promise<ChatResponse> {
  const { data } = await api.post<ChatResponse>(
    `/documents/${documentId}/chat`,
    {
      question,
      retrieval_method: retrievalMethod ?? "hybrid",
    },
    { timeout: 60000 },
  );
  return data;
}

export interface ExtractedIntelligenceItem {
  id: string;
  document_id: string;
  item_type: "deadline" | "event" | "date" | "action_item" | "entity";
  title: string;
  description: string | null;
  action_required: string | null;
  entities: Array<{ name: string; role_or_type?: string }> | null;
  raw_date_str: string | null;
  normalized_date: string | null;
  has_explicit_time: boolean;
  is_ambiguous: boolean;
  requires_confirmation: boolean;
  ambiguity_reason: string | null;
  is_confirmed: boolean;
  chunk_id: string | null;
  page_number: number | null;
  supporting_quote: string | null;
  created_at: string;
}

export interface DocumentIntelligenceResponse {
  document_id: string;
  items: ExtractedIntelligenceItem[];
  total: number;
  extraction_method?: string;
  extraction_notes?: string | null;
}

export async function extractDocumentIntelligence(
  documentId: string,
): Promise<DocumentIntelligenceResponse> {
  const { data } = await api.post<DocumentIntelligenceResponse>(
    `/documents/${documentId}/intelligence/extract`,
    undefined,
    { timeout: 120000 },
  );
  return data;
}

export async function getDocumentIntelligence(
  documentId: string,
): Promise<DocumentIntelligenceResponse> {
  const { data } = await api.get<DocumentIntelligenceResponse>(
    `/documents/${documentId}/intelligence`,
  );
  return data;
}

export async function updateExtractedItem(
  documentId: string,
  itemId: string,
  payload: Partial<ExtractedIntelligenceItem>,
): Promise<ExtractedIntelligenceItem> {
  const { data } = await api.patch<ExtractedIntelligenceItem>(
    `/documents/${documentId}/intelligence/${itemId}`,
    payload,
  );
  return data;
}

export interface ScheduledReminderRecord {
  id: string;
  user_id: string;
  document_id: string;
  document_name: string | null;
  extracted_item_id: string | null;
  title: string;
  description: string | null;
  action_required: string | null;
  due_date_utc: string;
  reminder_time_utc: string;
  lead_time_option: string;
  timezone: string;
  delivery_status: "pending" | "claimed" | "sent" | "failed" | "cancelled" | "dismissed";
  attempt_count: number;
  sent_at: string | null;
  next_retry_at: string | null;
  failure_reason: string | null;
  created_at: string;
}

export interface CreateReminderPayload {
  document_id: string;
  extracted_item_id?: string | null;
  title: string;
  due_date_utc: string;
  lead_time_option?: "7_days" | "3_days" | "1_day" | "same_day" | "custom";
  notification_time?: string;
  custom_time_utc?: string | null;
  timezone?: string;
  description?: string | null;
  action_required?: string | null;
}

export interface CreateBatchRemindersPayload {
  document_id: string;
  extracted_item_id?: string | null;
  title: string;
  due_date_utc: string;
  lead_time_options: ("7_days" | "3_days" | "1_day" | "same_day" | "custom")[];
  notification_time?: string;
  custom_time_utc?: string | null;
  timezone?: string;
  description?: string | null;
  action_required?: string | null;
}

export interface BatchReminderResponse {
  created: ScheduledReminderRecord[];
  skipped: string[];
  total_created: number;
}

export async function createReminder(
  payload: CreateReminderPayload,
): Promise<ScheduledReminderRecord> {
  const { data } = await api.post<ScheduledReminderRecord>("/reminders", payload);
  return data;
}

export async function createBatchReminders(
  payload: CreateBatchRemindersPayload,
): Promise<BatchReminderResponse> {
  const { data } = await api.post<BatchReminderResponse>("/reminders/batch", payload);
  return data;
}

export async function listReminders(
  status?: string,
  documentId?: string,
): Promise<{ items: ScheduledReminderRecord[]; total: number }> {
  const { data } = await api.get<{ items: ScheduledReminderRecord[]; total: number }>(
    "/reminders",
    { params: { status, document_id: documentId } },
  );
  return data;
}

export async function updateReminder(
  reminderId: string,
  payload: Partial<ScheduledReminderRecord>,
): Promise<ScheduledReminderRecord> {
  const { data } = await api.patch<ScheduledReminderRecord>(
    `/reminders/${reminderId}`,
    payload,
  );
  return data;
}

export async function deleteReminder(reminderId: string): Promise<void> {
  await api.delete(`/reminders/${reminderId}`);
}

