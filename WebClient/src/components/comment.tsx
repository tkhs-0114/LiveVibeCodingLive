// import { useState } from 'react';

interface CommentProps {
  name: string;
  text: string;
}

function Comment({ name, text }: CommentProps) {
  return (
    <div className="bg-white p-2 rounded mb-2 shadow">
      <strong>{name}:</strong> {text}
    </div>
  );
}

interface InputCommentProps {
  className?: string;
}

export function InputComment({ className }: InputCommentProps) {
  return (
    <div className={`bg-gray-100 rounded-lg p-2 mb-2 shadow ${className}`}>
      <textarea
        placeholder="コメントを書く"
        className="w-full h-24 p-2 rounded border border-gray-300 focus:outline-none focus:ring focus:border-blue-300 resize-none"
      />
    </div>
  );
}

interface CommentsProps {
  className?: string;
}

export default function Comments({ className }: CommentsProps) {
  const comments = [
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
    { id: 1, name: 'ユーザー1', text: 'コメント1' },
    { id: 2, name: 'ユーザー2', text: 'コメント2' },
    { id: 3, name: 'ユーザー3', text: 'コメント3' },
  ];

  return (
    <>
      <div className={`p-4 h-full min-h-0 overflow-y-scroll ${className}`}>
        {comments.map((comment) => (
          <Comment key={comment.id} name={comment.name} text={comment.text} />
        ))}
      </div>
    </>
  );
}
