'use client';

import { useEffect, useState } from 'react';

export function useAuth() {
  const [token, setToken] = useState<string | null>(null);

  useEffect(() => {
    const t = localStorage.getItem('token');
    setToken(t);
  }, []);

  const saveToken = (value: string) => {
    localStorage.setItem('token', value);
    setToken(value);
  };

  const logout = () => {
    localStorage.removeItem('token');
    setToken(null);
  };

  return { token, saveToken, logout };
}
