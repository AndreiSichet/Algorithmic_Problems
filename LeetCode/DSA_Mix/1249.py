class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        s=list(s)
        st=[]
        for i,c in enumerate(s):
            if c=='(':
                st.append(i)
            elif c==')':
                if st:
                    st.pop()
                else:
                    s[i]=''
        while st:
            s[st.pop()]=''
        return ''.join(s)

