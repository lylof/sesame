export interface UserBase {
  email: string;
}

export interface UserCreate extends UserBase {
  password: string;
}

export interface UserInDB extends UserBase {
  id: number;
  created_at: Date;
  updated_at: Date;
}

export interface UserPublic extends UserBase {
  id: number;
  created_at: Date;
}

export interface UserLogin {
  email: string;
  password: string;
}