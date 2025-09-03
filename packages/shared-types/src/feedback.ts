export interface FeedbackBase {
  is_relevant: boolean;
}

export interface FeedbackCreate extends FeedbackBase {
  job_offer_id: number;
  user_id: number;
}

export interface FeedbackInDB extends FeedbackBase {
  id: number;
  job_offer_id: number;
  user_id: number;
  created_at: Date;
  updated_at: Date;
}

export interface FeedbackPublic extends FeedbackBase {
  id: number;
  created_at: Date;
}