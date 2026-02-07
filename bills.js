import axios from 'axios';
import { API_BASE_URL } from '../config';

const billsAPI = axios.create({
  baseURL: `${API_BASE_URL}/bills`,
});

export const createBill = async (token, groupId, description, amount, splitData, sarcasticComment) => {
  const response = await billsAPI.post('/', {
    group_id: groupId,
    description,
    amount,
    split_data: splitData,
    sarcastic_comment: sarcasticComment,
  }, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return response.data;
};

export const getGroupBills = async (token, groupId) => {
  const response = await billsAPI.get(`/group/${groupId}`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return response.data;
};