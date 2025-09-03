export interface JobOfferBase {
  url: string;
  title: string;
  description_excerpt: string;
  discovered_at: Date;
}

export interface JobOfferCreate extends JobOfferBase {
  watch_id: number;
}

export interface JobOfferInDB extends JobOfferBase {
  id: number;
  watch_id: number;
  created_at: Date;
  updated_at: Date;
}

export interface JobOfferPublic extends JobOfferBase {
  id: number;
  created_at: Date;
}