class PipefyClient:
    @staticmethod
    def generate_create_card_mutation(nome: str, email: str, patrimonio: float) -> str:
        return f"""
        mutation {{
          createCard(input: {{
            pipe_id: 304861442,
            fields_attributes: [
              {{ field_id: "nome_do_cliente", field_value: "{nome}" }},
              {{ field_id: "email_do_cliente", field_value: "{email}" }},
              {{ field_id: "patrim_nio_do_cliente", field_value: "{patrimonio}" }}
            ]
          }}) {{
            card {{ id title }}
          }}
        }}
        """

    @staticmethod
    def generate_update_card_field_mutation(card_id: str, prioridade: str) -> str:
        # Removida a conversão int(card_id) para aceitar qualquer formato enviado pelo Pipefy
        return f"""
        mutation {{
          updateCardField(input: {{
            card_id: "{card_id}",
            field_id: "prioridade",
            new_value: "{prioridade}"
          }}) {{
            clientMutationId
          }}
        }}
        """

    @staticmethod
    def simulate_send_to_pipefy(mutation: str, action_name: str):
        print("\n" + "="*50)
        print(f" SIMULANDO ENVIO GRAPHQL PARA PIPEFY [{action_name}]")
        print("="*50)
        print(mutation.strip())
        print("="*50 + "\n")