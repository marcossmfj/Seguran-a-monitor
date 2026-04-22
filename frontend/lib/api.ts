import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export const api = axios.create({
  baseURL: API_URL,
});

export interface ScanCreate {
  target: string;
  type: string;
  sector?: string;
  custom_query?: string;
  selected_tools?: string[];
  is_scheduled?: boolean;
  frequency?: string;
}

export const scansApi = {
  list: () => api.get('/scans/'),
  get: (id: number) => api.get(`/scans/${id}`),
  create: (data: ScanCreate) => api.post('/scans/', data),
  delete: (id: number) => api.delete(`/scans/${id}`),
  stop: (id: number) => api.post(`/scans/${id}/stop`),
  alerts: () => api.get('/scans/alerts'),
  downloadReport: (id: number) => `${API_URL}/scans/${id}/report`,
};

export const toolsApi = {
  run: (tool: string, target: string) => api.post('/tools/run', { tool, target }),
};
