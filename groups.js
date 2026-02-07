import axios from 'axios';
import { API_BASE_URL } from '../config';

const groupsAPI = axios.create({
  baseURL: `${API_BASE_URL}/groups`,
});

export const createGroup = async (token, name, description) => {
  const response = await groupsAPI.post('/', { name, description }, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return response.data;
};

export const getUserGroups = async (token) => {
  const response = await groupsAPI.get('/', {
    headers: { Authorization: `Bearer ${token}` },
  });
  return response.data;
};

export const getGroup = async (token, groupId) => {
  const response = await groupsAPI.get(`/${groupId}`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return response.data;
};

export const addMemberToGroup = async (token, groupId, userId) => {
  const response = await groupsAPI.post(`/${groupId}/members/${userId}`, {}, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return response.data;
};