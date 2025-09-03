export interface WatchBase {
  name: string;
  site_url: string;
  keywords: string;
  location: string;
}

export interface WatchCreate extends WatchBase {
  // Tous les champs de WatchBase sont requis pour la création
}

export interface WatchInDB extends WatchBase {
  id: number;
  user_id: number;
  created_at: Date;
  updated_at: Date;
}

export interface WatchPublic extends WatchBase {
  id: number;
  created_at: Date;
}

export interface WatchUpdate {
  name?: string;
  site_url?: string;
  keywords?: string;
  location?: string;
}