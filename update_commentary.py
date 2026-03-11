import re

with open('src/portfolio_agent_dashboard/ui/commentary_page.py', 'r', encoding='utf-8') as f:
    content = f.read()

pattern = r'st\.subheader\("Persona Commentary"\).*'

new_code = '''st.subheader("Discussion Panel")
    
    # Map runs by persona for easy display
    run_map = {run.persona_key: run for run in bundle.runs}
    
    # Avatars mapping for a corporate, realistic feel
    avatar_map = {
        PersonaKey.CHIEF_ACTUARY: "https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&q=80&w=200&h=200",
        PersonaKey.LEGAL_COMPLIANCE_OFFICER: "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&q=80&w=200&h=200",
        PersonaKey.FRAUD_INVESTIGATOR: "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&q=80&w=200&h=200"
    }
    
    for idx, (persona_key, persona) in enumerate(PERSONAS.items()):
        run = run_map.get(persona_key)
        
        if not run:
            continue
            
        with st.chat_message(persona.display_name, avatar=avatar_map[persona_key]):
            st.markdown(f"**{persona.display_name}** | *v{persona.prompt_version}*")
            st.markdown("---")
            
            if run.status == RunStatus.COMPLETED:
                st.markdown(run.content)
                st.caption(f"⏱️ Analysis generated in {run.duration_ms / 1000:.2f}s")
            elif run.status == RunStatus.FAILED:
                st.error(f"Generation failed: {run.error_message}")
            else:
                st.info(f"Status: {run.status.value}")
'''

content = re.sub(pattern, new_code, content, flags=re.DOTALL)

with open('src/portfolio_agent_dashboard/ui/commentary_page.py', 'w', encoding='utf-8') as f:
    f.write(content)
