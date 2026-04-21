import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Plus, Sparkles } from "lucide-react";
import { reservas as api, clientes } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Modal from "../../components/ui/Modal";
import Badge from "../../components/ui/Badge";
import Input from "../../components/ui/Input";
import styles from "../shared/CrudPage.module.css";
import kitStyles from "./Reservas.module.css";

const TIPO_OPTIONS = ["demonstracao", "contrato", "locacao"];
const STATUS_OPTIONS = ["aberta", "separando", "separado", "enviado", "cancelado"];

export default function Reservas() {
  const qc = useQueryClient();
  const [modalOpen, setModalOpen] = useState(false);
  const [kitModal, setKitModal] = useState<any>(null);
  const [editing, setEditing] = useState<any>(null);
  const [form, setForm] = useState<any>({});

  const { data = [], isLoading } = useQuery({ queryKey: ["reservas"], queryFn: api.list });
  const { data: cliList = [] } = useQuery({ queryKey: ["clientes"], queryFn: clientes.list });

  const saveMut = useMutation({
    mutationFn: (d: any) => editing ? api.update(editing.id, d) : api.create(d),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["reservas"] }); close_(); },
  });

  const deleteMut = useMutation({ mutationFn: api.delete, onSuccess: () => qc.invalidateQueries({ queryKey: ["reservas"] }) });

  const kitMut = useMutation({
    mutationFn: (id: number) => api.sugerirKit(id),
    onSuccess: (data) => setKitModal(data),
  });

  function open(row?: any) {
    setEditing(row ?? null);
    setForm(row ?? { tipo: "demonstracao", status: "aberta", data_reserva: new Date().toISOString().slice(0, 10) });
    setModalOpen(true);
  }
  function close_() { setModalOpen(false); setEditing(null); setForm({}); }
  const f = (key: string) => ({ value: form[key] ?? "", onChange: (e: any) => setForm({ ...form, [key]: e.target.value }) });

  const columns = [
    { header: "#", accessor: "id" as const, width: "60px" },
    { header: "Tipo", accessor: (r: any) => <Badge label={r.tipo} color="blue" /> },
    { header: "Status", accessor: (r: any) => <Badge label={r.status} /> },
    { header: "Data", accessor: "data_reserva" as const },
    { header: "Retorno Previsto", accessor: (r: any) => r.data_retorno_prevista ?? "—" },
    {
      header: "Ações",
      accessor: (r: any) => (
        <div className={styles.rowActions}>
          <Button size="sm" variant="secondary" onClick={() => open(r)}>Editar</Button>
          <Button size="sm" variant="ghost" onClick={() => kitMut.mutate(r.id)} loading={kitMut.isPending}>
            <Sparkles size={12} /> KIT IA
          </Button>
          <Button size="sm" variant="danger" onClick={() => deleteMut.mutate(r.id)}>Excluir</Button>
        </div>
      ),
    },
  ];

  return (
    <div className={styles.page}>
      <div className={styles.header}>
        <h1>Reservas</h1>
        <Button size="sm" onClick={() => open()}><Plus size={14} /> Nova</Button>
      </div>
      <div className={styles.tableWrap}>
        <Table columns={columns as any} data={data} keyField="id" loading={isLoading} />
      </div>

      <Modal open={modalOpen} onClose={close_} title={editing ? "Editar Reserva" : "Nova Reserva"} size="md">
        <form onSubmit={(e) => { e.preventDefault(); saveMut.mutate(form); }} className={styles.form}>
          <div className={styles.grid2}>
            <div className={styles.field}>
              <label>Tipo *</label>
              <select value={form.tipo ?? "demonstracao"} onChange={(e) => setForm({ ...form, tipo: e.target.value })} required>
                {TIPO_OPTIONS.map((o) => <option key={o} value={o}>{o}</option>)}
              </select>
            </div>
            <div className={styles.field}>
              <label>Status</label>
              <select value={form.status ?? "aberta"} onChange={(e) => setForm({ ...form, status: e.target.value })}>
                {STATUS_OPTIONS.map((o) => <option key={o} value={o}>{o}</option>)}
              </select>
            </div>
            <div className={styles.field}>
              <label>Cliente</label>
              <select value={form.cliente_id ?? ""} onChange={(e) => setForm({ ...form, cliente_id: e.target.value ? +e.target.value : null })}>
                <option value="">—</option>
                {cliList.map((c: any) => <option key={c.id} value={c.id}>{c.nome}</option>)}
              </select>
            </div>
            <Input label="Data da Reserva *" type="date" {...f("data_reserva")} required />
            <Input label="Retorno Previsto" type="date" {...f("data_retorno_prevista")} />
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

      {kitModal && (
        <Modal open={!!kitModal} onClose={() => setKitModal(null)} title="Sugestão de KIT — IA" size="lg">
          <div className={kitStyles.kitResult}>
            {kitModal.sugestoes?.map((s: any, i: number) => (
              <div key={i} className={kitStyles.kitBlock}>
                <h3>Produto ID {s.produto_id} × {s.quantidade}</h3>
                <p className={kitStyles.kitDesc}>{s.kit?.descricao_kit}</p>
                <ul className={kitStyles.kitList}>
                  {s.kit?.itens?.map((item: any, j: number) => (
                    <li key={j}>
                      <strong>{item.part_number}</strong> — {item.descricao} (qtd: {item.quantidade})
                      {item.motivo && <span className={kitStyles.motivo}> — {item.motivo}</span>}
                    </li>
                  ))}
                </ul>
                {s.kit?.observacoes && <p className={kitStyles.obs}>{s.kit.observacoes}</p>}
              </div>
            ))}
          </div>
        </Modal>
      )}
    </div>
  );
}
