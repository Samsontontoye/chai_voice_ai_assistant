export type Intent =
  | "clinical"
  | "operational"
  | "unknown";

export interface ChatRequest {
  message: string;
  session_id?: string;
}

export interface ChatResponse {
  message: string;
  intent: Intent;
  response: string;
  status: string;
  session_id?: string;
}