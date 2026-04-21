import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Plus } from "lucide-react";
import { contratos as api, fornecedores } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Modal from "../../components/ui/Modal";
import Input from "../../components/ui/Input";
import Badge from "../../components/ui/Badge";
import styles from "../shared/CrudPage.module.css";

const STATUS_OPTIONS = ["ativo", "encerrado", "suspenso", "a_vencer"];
const TIPO_OPTIONS = ["manutencao", "suporte", "garantia_estendida"];

export default function ContratosServico() {
  const qc = useQueryClient();
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState<any>(null);
  const [form, setForm] = useState<any>({});

  const { data = [], isLoading } = useQuery({ queryKey: ["contratos-servico"], queryFn: api.listServico });
  const { data: fornList = [] } = useQuery({ queryKey: ["fornecedores"], queryFn: fornecedores.list });

  const saveMut = useMutation({
    mutationFn: (d: any) => editing ? api.updateServico(editing.id, d) : api.createServico(d),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["contratos-servico"] }); close_(); },
  });

  const deleteMut = useMutation({ mutationFn: api.deleteServico, onSuccess: () => qc.invalidateQueries({ queryKey: ["contratos-servico"] }) });

  function open(row?: any) { setEditing(row ?? null); setForm(row ?? { status: "ativo", tipo: "manutencao" }); setModalOpen(true); }
  function close_() { setModalOpen(false); setEditing(null); setForm({}); }
  const f = (key: string) => ({ value: form[key] ?? "", onChange: (e: any) => setForm({ ...form, [key]: e.target.value }) });

  const columns = [
    { header: "#", accessor: "id" as const, width: "60px" },
    { header: "Nº Contrato", accessor: "numero_contrato" as const },
    { header: "Tipo", accessor: "tipo" as const },
    { header: "Status", accessor: (r: any) => <Badge label={r.status} /> },
    { header: "Fim", accessor: (r: any) => r.data_fim ?? "—" },
    {
      header: "Ações",
      accessor: (r: any) => (
        <div className={styles.rowActions}>
          <Button size="sm" variant="secondary" onClick={() => open(r)}>Editar</Button>
          <Button size="sm" variant="danger" onClick={() => deleteMut.mutate(r.id)}>Excluir</Button>
        </div>
      ),
    },
  ];

  return (
    <div className={styles.page}>
      <div className={styles.header}>
        <h1>Contratos de Serviço</h1>
        <Button size="sm" onClick={() => open()}><Plus size={14} /> Novo</Button>
      </div>
      <div className={styles.tableWrap}>
        <Table columns={columns as any} data={data} keyField="id" loading={isLoading} />
      </div>
      <Modal open={modalOpen} onClose={close_} title={editing ? "Editar Contrato" : "Novo Contrato"} size="md">
        <form onSubmit={(e) => { e.preventDefault(); saveMut.mutate(form); }} className={styles.form}>
          <div className={styles.grid2}>
            <div className={styles.field}>
              <label>Fornecedor *</label>
              <select value={form.fornecedor_id ?? ""} onChange={(e) => setForm({ ...form, fornecedor_id: +e.target.value })} required>
                <option value="">Selecione...</option>
                {fornList.map((f: any) => <option key={f.id} value={f.id}>{f.nome}</option>)}
              </select>
            </div>
            <Input label="Nº Contrato *" {...f("numero_contrato")} required />
            <div className={styles.field}>
              <label>Tipo</label>
              <select value={form.tipo ?? "manutencao"} onChange={(e) => setForm({ ...form, tipo: e.target.value })}>
                {TIPO_OPTIONS.map((o) => <option key={o} value={o}>{o.replace(/_/g, " ")}</option>)}
              </select>
            </div>
            <div className={styles.field}>
              <label>Status</label>
              <select value={form.status ?? "ativo"} onChange={(e) => setForm({ ...form, status: e.target.value })}>
                {STATUS_OPTIONS.map((o) => <option key={o} value={o}>{o.replace(/_/g, " ")}</option>)}
              </select>
            </div>
            <Input label="Início" type="date" {...f("data_inicio")} />
            <Input label="Fim" type="date" {...f("data_fim")} />
          </div>
          <div className={styles.field}>
            <label>Observação</label>
            <textarea rows={2} {...f("observacao")} />
          </div>
          <div className={styles.actions}>
            <Button type="button" variant="secondary" onClick={close_}>Cancelar</Button>
            <Button type="submit" loading={saveMut.isPending}>Salvar</Button>
          </div>
        </form>
      </Modal>
    </div>
  );
}
