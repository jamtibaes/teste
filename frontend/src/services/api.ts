import axios from "axios";

const api = axios.create({
  baseURL: "/api/v1",
  headers: { "Content-Type": "application/json" },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem("token");
      window.location.href = "/login";
    }
    return Promise.reject(err);
  }
);

export default api;

export const dashboard = {
  summary: () => api.get("/dashboard/summary").then((r) => r.data),
};

export const fornecedores = {
  list: () => api.get("/fornecedores/").then((r) => r.data),
  create: (d: any) => api.post("/fornecedores/", d).then((r) => r.data),
  update: (id: number, d: any) => api.patch(`/fornecedores/${id}`, d).then((r) => r.data),
  delete: (id: number) => api.delete(`/fornecedores/${id}`),
};

export const clientes = {
  list: () => api.get("/clientes/").then((r) => r.data),
  get: (id: number) => api.get(`/clientes/${id}`).then((r) => r.data),
  create: (d: any) => api.post("/clientes/", d).then((r) => r.data),
  update: (id: number, d: any) => api.patch(`/clientes/${id}`, d).then((r) => r.data),
  delete: (id: number) => api.delete(`/clientes/${id}`),
  addContato: (id: number, d: any) => api.post(`/clientes/${id}/contatos`, d).then((r) => r.data),
  removeContato: (id: number, cid: number) => api.delete(`/clientes/${id}/contatos/${cid}`),
};

export const produtos = {
  list: () => api.get("/produtos/").then((r) => r.data),
  get: (id: number) => api.get(`/produtos/${id}`).then((r) => r.data),
  create: (d: any) => api.post("/produtos/", d).then((r) => r.data),
  update: (id: number, d: any) => api.patch(`/produtos/${id}`, d).then((r) => r.data),
  delete: (id: number) => api.delete(`/produtos/${id}`),
  categorias: () => api.get("/produtos/categorias").then((r) => r.data),
  criarCategoria: (d: any) => api.post("/produtos/categorias", d).then((r) => r.data),
  acessorios: (id: number) => api.get(`/produtos/${id}/acessorios`).then((r) => r.data),
  addAcessorio: (id: number, d: any) => api.post(`/produtos/${id}/acessorios`, d).then((r) => r.data),
};

export const acessorios = {
  list: () => api.get("/acessorios/").then((r) => r.data),
  create: (d: any) => api.post("/acessorios/", d).then((r) => r.data),
  update: (id: number, d: any) => api.patch(`/acessorios/${id}`, d).then((r) => r.data),
  delete: (id: number) => api.delete(`/acessorios/${id}`),
};

export const equipamentos = {
  list: (params?: any) => api.get("/equipamentos/", { params }).then((r) => r.data),
  get: (id: number) => api.get(`/equipamentos/${id}`).then((r) => r.data),
  create: (d: any) => api.post("/equipamentos/", d).then((r) => r.data),
  update: (id: number, d: any) => api.patch(`/equipamentos/${id}`, d).then((r) => r.data),
  delete: (id: number) => api.delete(`/equipamentos/${id}`),
  historico: (id: number) => api.get(`/equipamentos/${id}/historico`).then((r) => r.data),
  templateCsv: () => api.get("/equipamentos/template-csv", { responseType: "blob" }).then((r) => r.data),
  importarCsv: (file: File) => {
    const fd = new FormData();
    fd.append("file", file);
    return api.post("/equipamentos/importar-csv", fd, { headers: { "Content-Type": "multipart/form-data" } }).then((r) => r.data);
  },
};

export const contratos = {
  listEquip: () => api.get("/contratos/equipamento").then((r) => r.data),
  createEquip: (d: any) => api.post("/contratos/equipamento", d).then((r) => r.data),
  updateEquip: (id: number, d: any) => api.patch(`/contratos/equipamento/${id}`, d).then((r) => r.data),
  deleteEquip: (id: number) => api.delete(`/contratos/equipamento/${id}`),
  listServico: () => api.get("/contratos/servico").then((r) => r.data),
  createServico: (d: any) => api.post("/contratos/servico", d).then((r) => r.data),
  updateServico: (id: number, d: any) => api.patch(`/contratos/servico/${id}`, d).then((r) => r.data),
  deleteServico: (id: number) => api.delete(`/contratos/servico/${id}`),
};

export const localizacoes = {
  list: () => api.get("/localizacoes/").then((r) => r.data),
  create: (d: any) => api.post("/localizacoes/", d).then((r) => r.data),
  update: (id: number, d: any) => api.patch(`/localizacoes/${id}`, d).then((r) => r.data),
  delete: (id: number) => api.delete(`/localizacoes/${id}`),
};

export const recebimentos = {
  list: () => api.get("/recebimentos/").then((r) => r.data),
  get: (id: number) => api.get(`/recebimentos/${id}`).then((r) => r.data),
  create: (d: any) => api.post("/recebimentos/", d).then((r) => r.data),
};

export const reservas = {
  list: () => api.get("/reservas/").then((r) => r.data),
  get: (id: number) => api.get(`/reservas/${id}`).then((r) => r.data),
  create: (d: any) => api.post("/reservas/", d).then((r) => r.data),
  update: (id: number, d: any) => api.patch(`/reservas/${id}`, d).then((r) => r.data),
  delete: (id: number) => api.delete(`/reservas/${id}`),
  sugerirKit: (id: number) => api.post(`/reservas/${id}/sugerir-kit`).then((r) => r.data),
};

export const movimentacoes = {
  list: () => api.get("/movimentacoes/").then((r) => r.data),
  create: (d: any) => api.post("/movimentacoes/", d).then((r) => r.data),
};

export const inventarios = {
  list: () => api.get("/inventarios/").then((r) => r.data),
  get: (id: number) => api.get(`/inventarios/${id}`).then((r) => r.data),
  create: (d: any) => api.post("/inventarios/", d).then((r) => r.data),
  leituraRfid: (id: number, rfid: string) => api.post(`/inventarios/${id}/leitura-rfid`, { rfid_tag: rfid }).then((r) => r.data),
  concluir: (id: number) => api.patch(`/inventarios/${id}/concluir`).then((r) => r.data),
};

export const ia = {
  sugerirKit: (produto_id: number, quantidade: number, contexto?: string) =>
    api.post("/ia/sugerir-kit", { produto_id, quantidade, contexto }).then((r) => r.data),
  buscarPorAtributos: (query: string) =>
    api.post("/ia/buscar-por-atributos", { query }).then((r) => r.data),
};

export const auth = {
  login: (email: string, senha: string) =>
    api.post("/auth/login", { email, senha }).then((r) => r.data),
  me: () => api.get("/auth/me").then((r) => r.data),
};
